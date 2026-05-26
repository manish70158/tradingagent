#!/usr/bin/env python3
"""
Quick verification script to check if AWS Bedrock client is properly configured.
This script verifies the client can be instantiated without making actual API calls.
"""

import os
import sys


def check_environment_variables():
    """Check if required AWS environment variables are set."""
    print("Checking environment variables...")

    # Check for bearer token first (preferred method)
    bearer_token = os.getenv("AWS_BEARER_TOKEN_BEDROCK")
    if not bearer_token:
        # Check Claude settings
        import json
        from pathlib import Path
        settings_path = Path.home() / ".claude" / "settings.json"
        if settings_path.exists():
            try:
                with open(settings_path, "r") as f:
                    settings = json.load(f)
                    claude_env = settings.get("env", {})
                    bearer_token = claude_env.get("AWS_BEARER_TOKEN_BEDROCK")
                    if bearer_token:
                        print(f"  ✓ AWS_BEARER_TOKEN_BEDROCK: Found in ~/.claude/settings.json")
            except:
                pass

    if bearer_token:
        # Bearer token authentication
        masked = bearer_token[:12] + "..." if len(bearer_token) > 12 else "***"
        if not os.getenv("AWS_BEARER_TOKEN_BEDROCK"):
            print(f"  ✓ AWS_BEARER_TOKEN_BEDROCK: {masked} (from Claude settings)")
        else:
            print(f"  ✓ AWS_BEARER_TOKEN_BEDROCK: {masked}")

        region = os.getenv("AWS_REGION") or "us-east-1"
        print(f"  ✓ AWS_REGION: {region}")
        print("\n  ✓ Using bearer token authentication")
        return True

    # Check for access key authentication
    required_vars = ["AWS_ACCESS_KEY_ID", "AWS_SECRET_ACCESS_KEY", "AWS_REGION"]
    profile_var = os.getenv("AWS_PROFILE")

    missing_vars = []
    for var in required_vars:
        value = os.getenv(var)
        if value:
            # Mask the actual values for security
            masked = value[:8] + "..." if len(value) > 8 else "***"
            print(f"  ✓ {var}: {masked}")
        else:
            missing_vars.append(var)
            print(f"  ✗ {var}: Not set")

    if missing_vars and not profile_var:
        print(f"\n⚠️  Warning: Missing required environment variables: {', '.join(missing_vars)}")
        print("  Either set these variables, configure AWS_PROFILE, or use AWS_BEARER_TOKEN_BEDROCK")
        print("  Note: You can add AWS_BEARER_TOKEN_BEDROCK to ~/.claude/settings.json")
        return False
    elif profile_var:
        print(f"  ✓ AWS_PROFILE: {profile_var}")

    return True


def check_dependencies():
    """Check if required Python packages are installed."""
    print("\nChecking dependencies...")

    try:
        import langchain_aws
        version = getattr(langchain_aws, "__version__", "installed")
        print(f"  ✓ langchain-aws: {version}")
    except ImportError:
        print("  ✗ langchain-aws: Not installed")
        print("    Run: pip install langchain-aws")
        return False

    try:
        import boto3
        version = getattr(boto3, "__version__", "installed")
        print(f"  ✓ boto3: {version}")
    except ImportError:
        print("  ✗ boto3: Not installed")
        return False

    return True


def check_client_instantiation():
    """Check if Bedrock client can be instantiated."""
    print("\nChecking client instantiation...")

    try:
        from tradingagents.llm_clients import create_llm_client

        # Try to create a client (this doesn't make an API call)
        client = create_llm_client(
            provider="bedrock",
            model="us.anthropic.claude-sonnet-4-5-20250929-v1:0"
        )
        print("  ✓ Bedrock client created successfully")

        # Verify the client has the expected methods
        if hasattr(client, "get_llm"):
            print("  ✓ Client has get_llm() method")
        else:
            print("  ✗ Client missing get_llm() method")
            return False

        return True

    except ImportError as e:
        print(f"  ✗ Import error: {e}")
        return False
    except Exception as e:
        print(f"  ✗ Error creating client: {e}")
        return False


def check_model_catalog():
    """Check if Bedrock models are in the catalog."""
    print("\nChecking model catalog...")

    try:
        from tradingagents.llm_clients.model_catalog import MODEL_OPTIONS

        if "bedrock" in MODEL_OPTIONS:
            print("  ✓ Bedrock provider found in catalog")
            quick_models = MODEL_OPTIONS["bedrock"]["quick"]
            deep_models = MODEL_OPTIONS["bedrock"]["deep"]
            print(f"  ✓ Quick mode models: {len(quick_models)}")
            print(f"  ✓ Deep mode models: {len(deep_models)}")
            return True
        else:
            print("  ✗ Bedrock provider not found in catalog")
            return False

    except Exception as e:
        print(f"  ✗ Error checking catalog: {e}")
        return False


def main():
    """Run all verification checks."""
    print("=" * 60)
    print("AWS Bedrock Configuration Verification")
    print("=" * 60)

    checks = [
        ("Environment Variables", check_environment_variables),
        ("Dependencies", check_dependencies),
        ("Client Instantiation", check_client_instantiation),
        ("Model Catalog", check_model_catalog),
    ]

    results = []
    for name, check_func in checks:
        try:
            result = check_func()
            results.append((name, result))
        except Exception as e:
            print(f"\n✗ Unexpected error in {name}: {e}")
            results.append((name, False))

    # Summary
    print("\n" + "=" * 60)
    print("Summary")
    print("=" * 60)

    all_passed = True
    for name, result in results:
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"{status}: {name}")
        if not result:
            all_passed = False

    print("=" * 60)

    if all_passed:
        print("\n✓ All checks passed! Bedrock client is ready to use.")
        print("\nNext steps:")
        print("  1. Run: python examples/bedrock_example.py")
        print("  2. Or integrate Bedrock into your trading agents")
        return 0
    else:
        print("\n✗ Some checks failed. Please review the errors above.")
        print("\nFor setup instructions, see: BEDROCK_SETUP.md")
        return 1


if __name__ == "__main__":
    sys.exit(main())
