# AWS Bedrock Setup Guide

This guide explains how to configure and use AWS Bedrock with TradingAgents.

## Prerequisites

1. **AWS Account**: You need an active AWS account with Bedrock access enabled
2. **AWS Credentials**: IAM user credentials with appropriate Bedrock permissions
3. **Python Package**: The `langchain-aws` package (automatically installed with TradingAgents)

## Configuration

### Method 1: Bearer Token (Recommended for Claude Code Users)

If you're using Claude Code, you can add your AWS Bedrock bearer token to `~/.claude/settings.json`:

```json
{
  "env": {
    "AWS_BEARER_TOKEN_BEDROCK": "your_bearer_token_here",
    "AWS_REGION": "us-east-1"
  }
}
```

The Bedrock client will automatically detect and use this token from Claude settings.

Alternatively, set it as an environment variable:

```bash
export AWS_BEARER_TOKEN_BEDROCK=your_bearer_token
export AWS_REGION=us-east-1
```

### Method 2: Access Key + Secret Key

Set up your AWS credentials using environment variables:

```bash
# Required variables
export AWS_ACCESS_KEY_ID=your_access_key_id
export AWS_SECRET_ACCESS_KEY=your_secret_access_key
export AWS_REGION=us-east-1

# Optional: For temporary credentials
export AWS_SESSION_TOKEN=your_session_token
```

### Method 3: AWS Profile

Use AWS credentials profile:

```bash
export AWS_PROFILE=your_profile_name
```

### Using .env File

Create or update your `.env` file in the project root:

```bash
# Option 1: Bearer token (recommended)
AWS_BEARER_TOKEN_BEDROCK=your_bearer_token
AWS_REGION=us-east-1

# Option 2: Access key
AWS_ACCESS_KEY_ID=your_access_key_id
AWS_SECRET_ACCESS_KEY=your_secret_access_key
AWS_REGION=us-east-1

AWS_BEDROCK_MODEL_ID=us.anthropic.claude-sonnet-4-5-20250929-v1:0
```

## Available Models

AWS Bedrock supports multiple model families. Here are the most common ones:

### Anthropic Claude Models (via Bedrock)

- **Claude Opus 4.6**: `us.anthropic.claude-opus-4-6-20250929-v1:0`
- **Claude Sonnet 4.5**: `us.anthropic.claude-sonnet-4-5-20250929-v1:0`
- **Claude Haiku 4.5**: `us.anthropic.claude-haiku-4-5-20250929-v1:0`

### Meta Llama Models

- **Llama 3.3 70B Instruct**: `us.meta.llama3-3-70b-instruct-v1:0`

### Other Models

Bedrock also supports models from:
- Amazon Titan
- AI21 Labs Jurassic
- Cohere Command
- Stability AI

Check the [AWS Bedrock Model Catalog](https://docs.aws.amazon.com/bedrock/latest/userguide/model-ids.html) for the complete list.

## CLI Integration

AWS Bedrock is fully integrated into the TradingAgents CLI. When you run the CLI, you can select "AWS Bedrock" as your LLM provider:

```bash
tradingagents
```

The CLI will:
1. Prompt you to select "AWS Bedrock" as your provider
2. Check for AWS credentials (AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY, AWS_REGION)
3. Prompt for any missing credentials and save them to `.env`
4. Allow you to select from available Bedrock models
5. Configure Claude effort level if using Claude models

## Usage Examples

### CLI Usage

The easiest way to use Bedrock is through the CLI:

1. Run `tradingagents`
2. Select "AWS Bedrock" as your provider
3. Enter your AWS credentials if prompted
4. Select your preferred models (Claude Sonnet, Claude Opus, or Llama)
5. Configure effort level for Claude models if desired

### Programmatic Usage

```python
from tradingagents.llm_clients import create_llm_client

# Create Bedrock client
client = create_llm_client(
    provider="bedrock",
    model="us.anthropic.claude-sonnet-4-5-20250929-v1:0"
)

# Get LLM instance
llm = client.get_llm()

# Use the LLM
response = llm.invoke("Analyze AAPL stock performance")
print(response.content)
```

### With Custom Parameters

```python
client = create_llm_client(
    provider="bedrock",
    model="us.anthropic.claude-sonnet-4-5-20250929-v1:0",
    max_tokens=4096,
    timeout=60
)
```

### Using Different Models

```python
# Use Claude Opus for complex analysis
opus_client = create_llm_client(
    provider="bedrock",
    model="us.anthropic.claude-opus-4-6-20250929-v1:0"
)

# Use Llama for cost-effective tasks
llama_client = create_llm_client(
    provider="bedrock",
    model="us.meta.llama3-3-70b-instruct-v1:0"
)
```

## IAM Permissions

Your IAM user/role needs the following permissions:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "bedrock:InvokeModel",
        "bedrock:InvokeModelWithResponseStream"
      ],
      "Resource": [
        "arn:aws:bedrock:*::foundation-model/*"
      ]
    }
  ]
}
```

## Troubleshooting

### Authentication Errors

If you see authentication errors, verify:
1. AWS credentials are correctly set in environment variables
2. Your IAM user has the necessary Bedrock permissions
3. The AWS region supports Bedrock (not all regions have Bedrock)

### Model Access Errors

If you get "model access denied" errors:
1. Go to AWS Console → Bedrock → Model Access
2. Request access to the models you want to use
3. Wait for approval (usually instant for most models)

### Region Availability

Bedrock is not available in all AWS regions. Supported regions include:
- us-east-1 (US East - N. Virginia)
- us-west-2 (US West - Oregon)
- ap-southeast-1 (Singapore)
- eu-central-1 (Frankfurt)

Check [AWS Bedrock Regions](https://docs.aws.amazon.com/bedrock/latest/userguide/bedrock-regions.html) for the latest list.

## Cost Considerations

AWS Bedrock charges are based on:
1. **Input tokens**: Tokens sent to the model
2. **Output tokens**: Tokens generated by the model

Different models have different pricing. Claude models are generally more expensive but provide better quality. Llama models are more cost-effective.

See [AWS Bedrock Pricing](https://aws.amazon.com/bedrock/pricing/) for current rates.

## Examples

Check the `examples/bedrock_example.py` file for complete working examples:

```bash
python examples/bedrock_example.py
```

## Additional Resources

- [AWS Bedrock Documentation](https://docs.aws.amazon.com/bedrock/)
- [LangChain AWS Integration](https://python.langchain.com/docs/integrations/chat/bedrock)
- [Model IDs Reference](https://docs.aws.amazon.com/bedrock/latest/userguide/model-ids.html)
