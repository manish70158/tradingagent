import json
import os
import re
from pathlib import Path
from typing import Any, Optional

from langchain_aws import ChatBedrock

from .base_client import BaseLLMClient, normalize_content
from .validators import validate_model

_PASSTHROUGH_KWARGS = (
    "timeout", "max_retries", "credentials_profile_name",
    "callbacks", "max_tokens", "effort",
)

# Claude models on Bedrock that support the effort parameter
# Pattern matches: us.anthropic.claude-opus-*, us.anthropic.claude-sonnet-*
_EFFORT_PATTERN = re.compile(r"^us\.anthropic\.claude-(opus|sonnet)-", re.IGNORECASE)


def _supports_effort(model: str) -> bool:
    """Whether the Bedrock model accepts the effort parameter.

    Only Claude Opus and Sonnet models on Bedrock support effort.
    Haiku and non-Claude models do not.
    """
    return bool(_EFFORT_PATTERN.match(model))


def _load_claude_settings() -> dict:
    """Load environment variables from ~/.claude/settings.json.

    Returns the env dict from settings.json, or empty dict if not found.
    """
    settings_path = Path.home() / ".claude" / "settings.json"
    if not settings_path.exists():
        return {}

    try:
        with open(settings_path, "r") as f:
            settings = json.load(f)
            return settings.get("env", {})
    except (json.JSONDecodeError, OSError):
        return {}


def _get_bearer_token() -> Optional[str]:
    """Get AWS Bedrock bearer token from environment or Claude settings.

    Checks in order:
    1. AWS_BEARER_TOKEN_BEDROCK environment variable
    2. ~/.claude/settings.json env.AWS_BEARER_TOKEN_BEDROCK

    Returns the bearer token if found, None otherwise.
    """
    # Check environment variable first
    bearer_token = os.environ.get("AWS_BEARER_TOKEN_BEDROCK")
    if bearer_token:
        return bearer_token

    # Check Claude settings
    claude_env = _load_claude_settings()
    return claude_env.get("AWS_BEARER_TOKEN_BEDROCK")


class NormalizedChatBedrock(ChatBedrock):
    """ChatBedrock with normalized content output."""

    def invoke(self, input, config=None, **kwargs):
        return normalize_content(super().invoke(input, config, **kwargs))


class BedrockClient(BaseLLMClient):
    """Client for AWS Bedrock models.

    Requires environment variables:
        AWS_ACCESS_KEY_ID: AWS access key ID
        AWS_SECRET_ACCESS_KEY: AWS secret access key
        AWS_REGION: AWS region (e.g. us-east-1)
        AWS_SESSION_TOKEN: (Optional) AWS session token for temporary credentials

    Alternatively, can use AWS credentials profile:
        AWS_PROFILE: Name of AWS credentials profile
    """

    def __init__(self, model: str, base_url: Optional[str] = None, **kwargs):
        super().__init__(model, base_url, **kwargs)

    def get_llm(self) -> Any:
        """Return configured ChatBedrock instance."""
        self.warn_if_unknown_model()

        # Get region from environment or Claude settings
        claude_env = _load_claude_settings()
        region = os.environ.get("AWS_REGION") or claude_env.get("AWS_REGION") or "us-east-1"

        llm_kwargs = {
            "model_id": self.model,
            "region_name": region,
        }

        # Check for bearer token first (from environment or Claude settings)
        bearer_token = _get_bearer_token()

        if bearer_token:
            # Use bearer token authentication
            # For AWS Bedrock bearer token, we set it as an environment variable
            # that boto3 will pick up automatically
            os.environ["AWS_BEARER_TOKEN_BEDROCK"] = bearer_token
            # Bearer token authentication doesn't need explicit credentials
        else:
            # Fall back to access key/secret key authentication
            aws_access_key = os.environ.get("AWS_ACCESS_KEY_ID")
            aws_secret_key = os.environ.get("AWS_SECRET_ACCESS_KEY")
            aws_session_token = os.environ.get("AWS_SESSION_TOKEN")

            if aws_access_key and aws_secret_key:
                # Explicit credentials provided
                credentials = {
                    "aws_access_key_id": aws_access_key,
                    "aws_secret_access_key": aws_secret_key,
                }
                if aws_session_token:
                    credentials["aws_session_token"] = aws_session_token

                llm_kwargs["credentials"] = credentials

        for key in _PASSTHROUGH_KWARGS:
            if key not in self.kwargs:
                continue
            # Skip effort parameter for models that don't support it
            if key == "effort" and not _supports_effort(self.model):
                continue
            llm_kwargs[key] = self.kwargs[key]

        return NormalizedChatBedrock(**llm_kwargs)

    def validate_model(self) -> bool:
        """Validate model for Bedrock."""
        return validate_model("bedrock", self.model)
