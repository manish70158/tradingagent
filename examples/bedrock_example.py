"""
Example usage of AWS Bedrock client with TradingAgents.

Before running this example, set up your environment variables:
    export AWS_ACCESS_KEY_ID=your_access_key
    export AWS_SECRET_ACCESS_KEY=your_secret_key
    export AWS_REGION=us-east-1

Alternatively, you can use AWS credentials profile:
    export AWS_PROFILE=your_profile_name
"""

import os
from tradingagents.llm_clients import create_llm_client


def example_bedrock_basic():
    """Basic example using AWS Bedrock with Claude Sonnet."""
    # Ensure environment variables are set
    required_vars = ["AWS_ACCESS_KEY_ID", "AWS_SECRET_ACCESS_KEY", "AWS_REGION"]
    missing_vars = [var for var in required_vars if not os.getenv(var)]

    if missing_vars and not os.getenv("AWS_PROFILE"):
        print(f"Missing required environment variables: {', '.join(missing_vars)}")
        print("Please set AWS credentials or AWS_PROFILE")
        return

    # Create Bedrock client with Claude Sonnet 4.5
    client = create_llm_client(
        provider="bedrock",
        model="us.anthropic.claude-sonnet-4-5-20250929-v1:0"
    )

    # Get the LLM instance
    llm = client.get_llm()

    # Use the LLM
    response = llm.invoke("What is the current market sentiment for tech stocks?")
    print(f"Response: {response.content}")


def example_bedrock_with_parameters():
    """Example using Bedrock with custom parameters."""
    client = create_llm_client(
        provider="bedrock",
        model="us.anthropic.claude-sonnet-4-5-20250929-v1:0",
        max_tokens=2048,
        timeout=30
    )

    llm = client.get_llm()

    # Use the LLM with a more complex query
    query = """
    Analyze the following stock performance and provide insights:
    - Stock: AAPL
    - Current Price: $175.50
    - 52-week High: $199.62
    - 52-week Low: $164.08
    """

    response = llm.invoke(query)
    print(f"Analysis: {response.content}")


def example_bedrock_llama():
    """Example using Bedrock with Llama model."""
    client = create_llm_client(
        provider="bedrock",
        model="us.meta.llama3-3-70b-instruct-v1:0"
    )

    llm = client.get_llm()
    response = llm.invoke("What are the key factors to consider in stock analysis?")
    print(f"Response: {response.content}")


if __name__ == "__main__":
    print("AWS Bedrock Client Examples\n" + "=" * 50)

    print("\n1. Basic Claude Sonnet Example:")
    try:
        example_bedrock_basic()
    except Exception as e:
        print(f"Error: {e}")

    print("\n2. Claude with Custom Parameters:")
    try:
        example_bedrock_with_parameters()
    except Exception as e:
        print(f"Error: {e}")

    print("\n3. Llama Model Example:")
    try:
        example_bedrock_llama()
    except Exception as e:
        print(f"Error: {e}")
