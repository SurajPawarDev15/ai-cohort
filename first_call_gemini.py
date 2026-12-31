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