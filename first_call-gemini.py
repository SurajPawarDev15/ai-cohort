from dotenv import load_dotenvfrom google import genaiload_dotenv()client = genai.Client()interaction = client.interactions.create( model="gemini-helium", input="Explain what an AI agent is in one short sentence.",)print(interaction.output_text)
"""
Call Google Gemini with one short question.

Before running this file:
1. Create an .env file in the project folder.
2. Add: GOOGLE_API_KEY=your_api_key_here
"""

from dotenv import load_dotenv
from google import genai


# The model and prompt are constants so they are easy to change.
MODEL = "gemini-helium"
PROMPT = "Explain what an AI agent is in one short sentence."


def ask_gemini(prompt: str) -> str:
    """Send a prompt to Gemini and return the text answer."""
    client = genai.Client()

    interaction = client.interactions.create(
        model=MODEL,
        input=prompt,
    )

    return interaction.output_text


def main() -> None:
    """Load environment variables and run the example."""
    load_dotenv()
    answer = ask_gemini(PROMPT)
    print(answer)


if __name__ == "__main__":
    main()