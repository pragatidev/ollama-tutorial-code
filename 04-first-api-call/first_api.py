"""
Your First Ollama API Call
Lecture 3.3: Making programmatic calls to Ollama

This script demonstrates the fundamental concepts of calling Ollama's API:
- Importing the ollama client
- Structuring a message
- Sending a request
- Handling the response
"""

import ollama

def main():
    print("=" * 60)
    print("Your First Ollama API Call")
    print("=" * 60)
    print()

    # The model we want to use
    model = "llama3.2:3b"

    # Our message to the AI
    prompt = "Explain what a local LLM is in one sentence."

    print(f"Sending message to {model}...")
    print(f"Prompt: {prompt}")
    print()

    try:
        # Make the API call
        response = ollama.chat(
            model=model,
            messages=[
                {
                    'role': 'user',
                    'content': prompt,
                },
            ],
        )

        # Extract the AI's response
        ai_response = response['message']['content']

        print("Response from AI:")
        print("-" * 60)
        print(ai_response)
        print("-" * 60)
        print()

        # Print some metadata
        print("Response metadata:")
        print(f"  Model: {response['model']}")
        print(f"  Created at: {response['created_at']}")
        print(f"  Done: {response['done']}")
        print()

    except Exception as e:
        print(f"Error: {e}")
        print()
        print("Troubleshooting:")
        print(f"  1. Is Ollama running? Check with: ollama serve")
        print(f"  2. Is the model downloaded? Check with: ollama list")
        print(f"  3. Download model: ollama pull {model}")

if __name__ == "__main__":
    main()
