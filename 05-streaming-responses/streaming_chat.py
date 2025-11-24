"""
Streaming Responses for Better User Experience
Lecture 3.4: Implementing real-time streaming responses

This script demonstrates streaming - showing the AI's response word by word
as it generates, just like ChatGPT does. Much better UX than waiting for
the complete response!

Key concept: `for chunk in response:`
"""

import ollama
import sys

def streaming_chat():
    """Interactive chat with streaming responses."""

    print("=" * 60)
    print("Streaming Chat with Ollama")
    print("=" * 60)
    print("\nType 'quit' to exit")
    print("Watch the response stream in real-time!\n")

    model = "llama3.2:3b"

    while True:
        # Get user input
        user_input = input("You: ")

        # Check for exit
        if user_input.lower() in ['quit', 'exit', 'bye']:
            print("\nGoodbye! 👋")
            break

        if not user_input.strip():
            continue

        try:
            # Print AI prefix
            print("AI: ", end="", flush=True)

            # The key difference: stream=True
            response = ollama.chat(
                model=model,
                messages=[
                    {
                        'role': 'user',
                        'content': user_input,
                    },
                ],
                stream=True,  # This enables streaming!
            )

            # To handle these chunks, we can't just print the response directly anymore.
            # We need to loop through it. Let's write a simple for loop:
            for chunk in response:
                # Each chunk contains a piece of the response
                content = chunk['message']['content']

                # Print it immediately (without newline)
                print(content, end="", flush=True)

            # Add newline after response is complete
            print("\n")

        except Exception as e:
            print(f"\nError: {e}")
            print("Make sure Ollama is running and model is downloaded.\n")
            break


def single_prompt_streaming():
    """Demonstrate streaming with a single prompt."""

    print("\n" + "=" * 60)
    print("Single Prompt Streaming Demo")
    print("=" * 60)
    print()

    model = "llama3.2:3b"
    prompt = "Write a haiku about local AI"

    print(f"Prompt: {prompt}")
    print(f"Model: {model}")
    print("\nResponse (streaming):")
    print("-" * 60)

    try:
        response = ollama.chat(
            model=model,
            messages=[
                {
                    'role': 'user',
                    'content': prompt,
                },
            ],
            stream=True,
        )

        # For each chunk in the streaming response
        for chunk in response:
            # Extract the content
            content = chunk['message']['content']

            # Print immediately
            print(content, end="", flush=True)

        print("\n" + "-" * 60)
        print("\nNotice how the words appeared one by one?")
        print("That's the power of streaming!")
        print()

    except Exception as e:
        print(f"Error: {e}\n")


def compare_streaming_vs_non_streaming():
    """Compare streaming vs non-streaming responses."""

    print("\n" + "=" * 60)
    print("Comparison: Streaming vs Non-Streaming")
    print("=" * 60)
    print()

    model = "llama3.2:3b"
    prompt = "Count from 1 to 5 slowly with explanations"

    # Non-streaming (wait for everything)
    print("[Non-Streaming] Waiting for complete response...")
    print("-" * 60)

    import time
    start = time.time()

    try:
        response = ollama.chat(
            model=model,
            messages=[
                {
                    'role': 'user',
                    'content': prompt,
                },
            ],
            stream=False,
        )

        elapsed = time.time() - start

        print(response['message']['content'])
        print("-" * 60)
        print(f"Total wait time: {elapsed:.2f} seconds")
        print("(You had to wait for the entire response!)")
        print()

        # Streaming (see it as it comes)
        print("\n[Streaming] See response as it generates...")
        print("-" * 60)

        start = time.time()

        response = ollama.chat(
            model=model,
            messages=[
                {
                    'role': 'user',
                    'content': prompt,
                },
            ],
            stream=True,
        )

        for chunk in response:
            print(chunk['message']['content'], end="", flush=True)

        elapsed = time.time() - start

        print("\n" + "-" * 60)
        print(f"Total time: {elapsed:.2f} seconds")
        print("(But you saw results immediately!)")
        print()

    except Exception as e:
        print(f"Error: {e}\n")


if __name__ == "__main__":
    # Uncomment the demo you want to run:

    # 1. Interactive streaming chat (recommended to try first)
    streaming_chat()

    # 2. Single prompt streaming demo
    # single_prompt_streaming()

    # 3. Compare streaming vs non-streaming
    # compare_streaming_vs_non_streaming()
