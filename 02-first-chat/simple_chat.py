"""
Simple Terminal Chat with Ollama
Lecture 2.2: Your First AI Chat

This script demonstrates the most basic way to chat with Ollama
using the official Python client.
"""

import ollama

def main():
    print("=" * 60)
    print("Simple Ollama Chat")
    print("=" * 60)
    print("\nType 'quit' or 'exit' to end the conversation\n")

    # Model to use
    model = "llama3.2:3b"

    while True:
        # Get user input
        user_input = input("You: ")

        # Check for exit commands
        if user_input.lower() in ['quit', 'exit', 'bye']:
            print("\nGoodbye! 👋")
            break

        # Skip empty input
        if not user_input.strip():
            continue

        try:
            # Send message to Ollama
            print("AI: ", end="", flush=True)

            response = ollama.chat(
                model=model,
                messages=[
                    {
                        'role': 'user',
                        'content': user_input,
                    },
                ],
            )

            # Print the response
            print(response['message']['content'])
            print()  # Add blank line for readability

        except Exception as e:
            print(f"\nError: {e}")
            print("Make sure Ollama is running and the model is downloaded.")
            print(f"Run: ollama pull {model}\n")
            break

if __name__ == "__main__":
    main()
