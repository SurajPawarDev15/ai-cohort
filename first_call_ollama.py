import ollama
MODEL = "gemma3:1b"

def ask_ollama(prompt):
    response = ollama.chat(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": "You are a helpful AI assistant. Explain concepts in simple language."
            },
            {
                "role": "user",
                "content": prompt
            }
        ]
    )
    return response["message"]["content"]


def main():
    prompt = "Explain Generative AI with a real-world example."
    print("\nConnecting to local Ollama model...\n")
    try:
        answer = ask_ollama(prompt)
        print("AI Response:")
        print("-" * 50)
        print(answer)
    except Exception as error:
        print("Error:", error)
if __name__ == "__main__":
    main()
