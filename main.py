import os
import argparse
from dotenv import load_dotenv

from openai import OpenAI


def main():
    load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")

    if not api_key:
        raise RuntimeError("OpenRouter API Key not found")

    parser = argparse.ArgumentParser(description="AI Coding Agent, Built by Jc")
    parser.add_argument("user_prompt", type=str, help="Input your prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    # now we can access args.user_prompt and args.verbose

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )

    messages: Iterable[ChatCompletionMessageParam] = [
        {"role": "user", "content": args.user_prompt}
    ]

    response = client.chat.completions.create(
        model="openrouter/free",
        messages=messages,
    )

    if not response.usage:
        raise RuntimeError("No response from OpenAi, check your API Key")

    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {response.usage.prompt_tokens}")
        print(f"Response tokens: {response.usage.completion_tokens}")
        print("Response:")

    print(response.choices[0].message.content)


if __name__ == "__main__":
    main()
