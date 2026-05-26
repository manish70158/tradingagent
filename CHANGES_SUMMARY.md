# AWS Bedrock Integration - Changes Summary

## Overview

AWS Bedrock support has been successfully integrated into TradingAgents. You can now use Claude and other models via AWS Bedrock infrastructure.

## Files Created

### 1. `tradingagents/llm_clients/bedrock_client.py`
- New Bedrock client implementation
- **Bearer token authentication** support (reads from `~/.claude/settings.json`)
- Handles AWS credentials (bearer token, access key/secret key, or profile)
- Supports all Bedrock-hosted models (Claude, Llama, Titan, etc.)
- Implements content normalization for consistent output
- Supports Claude "effort" parameter for Opus and Sonnet models
- Automatic effort parameter filtering for non-supporting models
- Added `_load_claude_settings()` to read Claude Code settings
- Added `_get_bearer_token()` to check multiple sources
- Reads AWS_REGION from Claude settings if available

### 2. `BEDROCK_SETUP.md`
- Comprehensive setup guide
- Environment variable configuration
- Available models list
- IAM permissions requirements
- Troubleshooting guide
- Cost considerations

### 3. `examples/bedrock_example.py`
- Working code examples
- Basic usage patterns
- Advanced configurations
- Multiple model examples (Claude Sonnet, Claude Opus, Llama)

### 4. `verify_bedrock.py`
- Verification script to test setup
- **Detects bearer token from Claude settings**
- Checks environment variables
- Verifies dependencies
- Tests client instantiation
- Validates model catalog
- Shows authentication method being used

## Files Modified

### 1. `tradingagents/llm_clients/factory.py`
- Added Bedrock provider to the factory
- Routes "bedrock" provider to BedrockClient

### 2. `tradingagents/llm_clients/api_key_env.py`
- Added Bedrock to provider API key mapping
- Maps to AWS_ACCESS_KEY_ID for authentication checks

### 3. `tradingagents/llm_clients/model_catalog.py`
- Added Bedrock models to the catalog
- Quick mode: Sonnet 4.5, Haiku 4.5, Llama 3.3
- Deep mode: Opus 4.6, Sonnet 4.5, Llama 3.3

### 4. `.env.enterprise.example`
- Updated with correct AWS Bedrock configuration
- Fixed model ID format from "Sonnet 4.5" to proper format:
  `us.anthropic.claude-sonnet-4-5-20250929-v1:0`
- Added comments for optional variables

### 5. `pyproject.toml`
- Added `langchain-aws>=0.2.11` dependency
- Automatically installs boto3 and AWS SDK dependencies

### 6. `tests/test_api_key_env.py`
- Added Bedrock to test suite
- Fixed corrupted test entry
- Validates Bedrock provider configuration

### 7. `cli/utils.py`
- Added "AWS Bedrock" to provider selection menu
- Added `ensure_bedrock_credentials()` function with bearer token support
- **Automatically detects bearer token from `~/.claude/settings.json`**
- Offers choice between bearer token or access key authentication
- Prompts for credentials only if not found
- Saves credentials to `.env` file
- Added `_load_claude_settings()` helper function

### 8. `cli/main.py`
- Added Bedrock credentials validation after provider selection
- Added Claude effort configuration for Bedrock when using Claude models
- Integrated Bedrock into the CLI workflow

## Dependencies Installed

- `langchain-aws` (v1.5.0)
- `boto3` (v1.43.14)
- `botocore` (v1.43.14)
- `s3transfer` (v0.17.0)

## How to Use

### 1. Set Up AWS Credentials

**Option A: Bearer Token (Recommended for Claude Code)**

Add to `~/.claude/settings.json`:
```json
{
  "env": {
    "AWS_BEARER_TOKEN_BEDROCK": "your_bearer_token",
    "AWS_REGION": "us-east-1"
  }
}
```

**Option B: Access Key + Secret Key**

```bash
export AWS_ACCESS_KEY_ID=your_access_key
export AWS_SECRET_ACCESS_KEY=your_secret_key
export AWS_REGION=us-east-1
```

**Option C: AWS Profile**
```bash
export AWS_PROFILE=your_profile
```

**Note:** If you already have `AWS_BEARER_TOKEN_BEDROCK` in `~/.claude/settings.json`, it will be detected automatically!

### 2. Use in Your Code

```python
from tradingagents.llm_clients import create_llm_client

# Create Bedrock client
client = create_llm_client(
    provider="bedrock",
    model="us.anthropic.claude-sonnet-4-5-20250929-v1:0"
)

# Get LLM instance
llm = client.get_llm()

# Use the model
response = llm.invoke("Your prompt here")
print(response.content)
```

### 3. Verify Setup

```bash
python verify_bedrock.py
```

This will check:
- Environment variables
- Dependencies
- Client instantiation
- Model catalog configuration

## Available Models

### Claude Models (Anthropic via Bedrock)
- **Opus 4.6**: `us.anthropic.claude-opus-4-6-20250929-v1:0`
- **Sonnet 4.5**: `us.anthropic.claude-sonnet-4-5-20250929-v1:0`
- **Haiku 4.5**: `us.anthropic.claude-haiku-4-5-20250929-v1:0`

### Meta Models
- **Llama 3.3 70B**: `us.meta.llama3-3-70b-instruct-v1:0`

### Other Supported Families
- Amazon Titan
- AI21 Labs Jurassic
- Cohere Command
- Stability AI

See AWS Bedrock Model Catalog for complete list.

## Testing

Current test status:
- ✓ Dependencies installed
- ✓ Client instantiation working
- ✓ Model catalog configured
- ⚠ Environment variables (need user configuration)

To run tests:
```bash
pytest tests/test_api_key_env.py -v
```

## Next Steps

1. **Configure AWS Credentials**: Set up your AWS access keys or profile
2. **Request Model Access**: In AWS Console, go to Bedrock → Model Access
3. **Test Connection**: Run `python verify_bedrock.py`
4. **Try Examples**: Run `python examples/bedrock_example.py`
5. **Integrate**: Use Bedrock in your trading agents

## Important Notes

### IAM Permissions Required
Your AWS IAM user/role needs:
- `bedrock:InvokeModel`
- `bedrock:InvokeModelWithResponseStream`

### Supported Regions
Bedrock is available in:
- us-east-1 (N. Virginia)
- us-west-2 (Oregon)
- ap-southeast-1 (Singapore)
- eu-central-1 (Frankfurt)

Not all regions support all models. Check AWS documentation for availability.

### Cost Considerations
- Charged per input/output token
- Claude models: Higher cost, better quality
- Llama models: Lower cost, good for high-volume tasks
- Check AWS Bedrock Pricing for current rates

## Troubleshooting

### "Model access denied"
Go to AWS Console → Bedrock → Model Access and request access to models.

### Authentication errors
Verify AWS credentials are correctly set and have proper IAM permissions.

### Region errors
Ensure AWS_REGION is set to a region that supports Bedrock.

## Documentation

- Setup Guide: `BEDROCK_SETUP.md`
- Examples: `examples/bedrock_example.py`
- Verification: `verify_bedrock.py`
- AWS Docs: https://docs.aws.amazon.com/bedrock/

## Support

For issues or questions:
1. Check `BEDROCK_SETUP.md` for detailed setup instructions
2. Run `python verify_bedrock.py` to diagnose issues
3. Review AWS Bedrock documentation
4. Check IAM permissions in AWS Console
