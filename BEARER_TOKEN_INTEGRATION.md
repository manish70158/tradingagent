# AWS Bedrock Bearer Token Integration

## ✅ Authentication via ~/.claude/settings.json

AWS Bedrock now supports **bearer token authentication** by reading credentials directly from your Claude Code settings file.

## How It Works

The Bedrock client checks for credentials in this order:

1. **AWS_BEARER_TOKEN_BEDROCK** environment variable
2. **~/.claude/settings.json** → `env.AWS_BEARER_TOKEN_BEDROCK`
3. **AWS_ACCESS_KEY_ID** + **AWS_SECRET_ACCESS_KEY** environment variables
4. **AWS_PROFILE** credential profile
5. **Prompt user** if none found

## Your Current Setup

✅ **Bearer token detected** from `~/.claude/settings.json`:

```json
{
  "env": {
    "AWS_BEARER_TOKEN_BEDROCK": "ABSKQmVkcm9ja0FQSUtleS...",
    "AWS_REGION": "us-east-1"
  }
}
```

## Verification

Run the verification script to confirm:

```bash
python verify_bedrock.py
```

Expected output:
```
✓ AWS_BEARER_TOKEN_BEDROCK: Found in ~/.claude/settings.json
✓ AWS_REGION: us-east-1
✓ Using bearer token authentication
```

## Advantages of Bearer Token

✅ **No credential duplication** - Uses existing Claude Code settings
✅ **Automatic detection** - No manual configuration needed
✅ **Secure** - Token stored in Claude's protected settings
✅ **Convenient** - Works across all projects automatically
✅ **Centralized** - One place to manage AWS credentials

## CLI Behavior

When you run the TradingAgents CLI:

```bash
tradingagents
# Select: AWS Bedrock
```

The CLI will:
1. Check for bearer token in Claude settings
2. Automatically use it if found
3. Display: "✓ Using AWS_BEARER_TOKEN_BEDROCK from Claude settings"
4. Skip prompting for AWS credentials

## Manual Bearer Token Setup

If you need to add or update the bearer token manually:

### In ~/.claude/settings.json:

```json
{
  "env": {
    "AWS_BEARER_TOKEN_BEDROCK": "your_bearer_token_here",
    "AWS_REGION": "us-east-1"
  }
}
```

### Or as environment variable:

```bash
export AWS_BEARER_TOKEN_BEDROCK=your_bearer_token
```

### Or in .env file:

```bash
AWS_BEARER_TOKEN_BEDROCK=your_bearer_token
AWS_REGION=us-east-1
```

## Claude Settings Integration

The Bedrock client automatically reads from `~/.claude/settings.json` and loads:
- `AWS_BEARER_TOKEN_BEDROCK`
- `AWS_REGION`
- Any other AWS-related environment variables

This means you can manage all AWS Bedrock configuration in one central location.

## Model Configuration

Your Claude settings also specify the model:

```json
{
  "env": {
    "ANTHROPIC_MODEL": "us.anthropic.claude-sonnet-4-5-20250929-v1:0",
    "CLAUDE_CODE_SUBAGENT_MODEL": "us.anthropic.claude-sonnet-4-5-20250929-v1:0"
  }
}
```

## Testing Bearer Token Authentication

### Quick Test:

```python
from tradingagents.llm_clients import create_llm_client

# Bearer token will be automatically loaded from Claude settings
client = create_llm_client(
    provider="bedrock",
    model="us.anthropic.claude-sonnet-4-5-20250929-v1:0"
)

llm = client.get_llm()
response = llm.invoke("Test authentication")
print(response.content)
```

### Full Example:

```bash
python examples/bedrock_example.py
```

## Fallback to Access Keys

If bearer token is not available, the client will fall back to:

1. **AWS_ACCESS_KEY_ID** + **AWS_SECRET_ACCESS_KEY**
2. **AWS_PROFILE**
3. **Interactive prompt** during CLI usage

## Security Notes

✅ Bearer token is stored securely in `~/.claude/settings.json`
✅ Token is not exposed in environment variables (unless explicitly set)
✅ Token is automatically masked in verification output
✅ No credentials hardcoded in code

## Troubleshooting

### Token not detected?

Check if `~/.claude/settings.json` exists and contains:
```bash
cat ~/.claude/settings.json | grep AWS_BEARER_TOKEN_BEDROCK
```

### Token invalid?

Verify the token format and expiration with AWS:
```bash
aws bedrock list-foundation-models --region us-east-1
```

### Permission errors?

Ensure your bearer token has Bedrock permissions:
- `bedrock:InvokeModel`
- `bedrock:InvokeModelWithResponseStream`

## Code Changes

The following files were updated to support bearer token authentication:

### 1. `tradingagents/llm_clients/bedrock_client.py`
- Added `_load_claude_settings()` function
- Added `_get_bearer_token()` function
- Updated `get_llm()` to check bearer token first
- Reads region from Claude settings if available

### 2. `cli/utils.py`
- Added `_load_claude_settings()` helper
- Updated `ensure_bedrock_credentials()`:
  - Checks for bearer token first
  - Displays friendly message when found
  - Offers bearer token option in interactive prompt

### 3. `verify_bedrock.py`
- Updated environment variable check
- Detects bearer token from Claude settings
- Shows authentication method being used

### 4. `.env.enterprise.example`
- Added bearer token option
- Documented Claude settings integration
- Updated comments

### 5. `BEDROCK_SETUP.md`
- Added bearer token authentication section
- Documented Claude settings integration
- Reordered methods by preference

## Complete Authentication Flow

```
1. Check AWS_BEARER_TOKEN_BEDROCK in environment
   ↓ (not found)
2. Check ~/.claude/settings.json → env.AWS_BEARER_TOKEN_BEDROCK
   ↓ (not found)
3. Check AWS_ACCESS_KEY_ID + AWS_SECRET_ACCESS_KEY in environment
   ↓ (not found)
4. Check AWS_PROFILE in environment
   ↓ (not found)
5. Prompt user for credentials (CLI only)
```

## Summary

✅ **Bearer token authentication is now fully integrated**
✅ **Automatically detects credentials from Claude settings**
✅ **No manual configuration needed for Claude Code users**
✅ **Secure and convenient authentication**
✅ **Full backward compatibility with access key authentication**

---

**Your AWS Bedrock is now ready to use with bearer token authentication!**

For questions, see `BEDROCK_SETUP.md` or run `python verify_bedrock.py`
