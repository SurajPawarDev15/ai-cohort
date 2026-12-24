from dotenv import load_dotenvimport anthropicload_dotenv()client = anthropic.Anthropic()message = client.messages.create( model="claude-haiku-5-5", max_tokens=1024, messages=[ {"role": "user", "content": "Explain what an AI agent is in one short sentence."} ],)for block in message.content: if block.type == "text": print(block.text)
"""
Call Anthropic Claude with one short question.

Before running this file:
1. Create an .env file in the project folder.
2. Add: ANTHROPIC_API_KEY=your_api_key_here
"""

from dotenv import load_dotenv
import anthropic


# The model and prompt are constants so they are easy to change.
MODEL = "claude-haiku-5-5"
PROMPT = "Explain what an AI agent is in one short sentence."
MAX_OUTPUT_TOKENS = 1024


def ask_claude(prompt: str) -> str:
    """Send a prompt to Claude and return the text answer."""
    client = anthropic.Anthropic()

    message = client.messages.create(
        model=MODEL,
        max_tokens=MAX_OUTPUT_TOKENS,
        messages=[
            {
                "role": "user",
                "content": prompt,
            }
        ],
    )

    # A response may contain several blocks, so collect only text blocks.
    text_parts = [
        block.text
        for block in message.content
        if block.type == "text"
    ]

    return "\n".join(text_parts)


def main() -> None:
    """Load environment variables and run the example."""
    load_dotenv()
    answer = ask_claude(PROMPT)
    print(answer)


if __name__ == "__main__":
    main()