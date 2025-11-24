"""
Document Summarizer Project
Lecture 3.5: Complete project putting everything together

This project demonstrates:
- File handling
- Text processing
- Streaming responses
- Error handling
- User interaction
"""

import ollama
import os
from pathlib import Path

def read_document(file_path):
    """Read text from a file."""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        raise Exception(f"File not found: {file_path}")
    except Exception as e:
        raise Exception(f"Error reading file: {e}")


def summarize_text(text, model="llama3.2:3b", max_length=200):
    """Summarize text using Ollama with streaming."""

    # Create the prompt
    prompt = f"""Summarize the following text in about {max_length} words.
Be concise but capture the main points.

Text to summarize:
{text}

Summary:"""

    print("Generating summary...\n")
    print("-" * 60)

    try:
        # Call Ollama with streaming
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

        # Collect the summary
        summary = ""
        for chunk in response:
            content = chunk['message']['content']
            print(content, end="", flush=True)
            summary += content

        print("\n" + "-" * 60)
        return summary

    except Exception as e:
        raise Exception(f"Error generating summary: {e}")


def save_summary(summary, output_path):
    """Save summary to a file."""
    try:
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(summary)
        print(f"\nSummary saved to: {output_path}")
    except Exception as e:
        raise Exception(f"Error saving summary: {e}")


def interactive_mode():
    """Interactive mode for summarizing files."""

    print("=" * 60)
    print("Document Summarizer")
    print("=" * 60)
    print()

    while True:
        # Get file path from user
        file_path = input("Enter file path to summarize (or 'quit' to exit): ").strip()

        if file_path.lower() in ['quit', 'exit', 'q']:
            print("\nGoodbye!")
            break

        if not file_path:
            continue

        try:
            # Read the document
            print(f"\nReading {file_path}...")
            text = read_document(file_path)

            # Show document stats
            word_count = len(text.split())
            char_count = len(text)
            print(f"Document loaded: {word_count} words, {char_count} characters\n")

            # Get summary length preference
            try:
                max_words = input("Max summary length in words (default: 200): ").strip()
                max_words = int(max_words) if max_words else 200
            except ValueError:
                max_words = 200

            # Generate summary
            summary = summarize_text(text, max_length=max_words)

            # Ask if user wants to save
            save = input("\nSave summary to file? (y/n): ").strip().lower()
            if save == 'y':
                # Generate output filename
                input_path = Path(file_path)
                output_path = input_path.parent / f"{input_path.stem}_summary.txt"

                # Allow custom output path
                custom = input(f"Save as '{output_path}'? (Enter for yes, or type new path): ").strip()
                if custom:
                    output_path = Path(custom)

                save_summary(summary, output_path)

            print()

        except Exception as e:
            print(f"\nError: {e}\n")
            continue


def command_line_mode(file_path, output_path=None, max_length=200):
    """Command-line mode for scripting."""

    try:
        print(f"Reading {file_path}...")
        text = read_document(file_path)

        print(f"Generating summary (max {max_length} words)...")
        summary = summarize_text(text, max_length=max_length)

        if output_path:
            save_summary(summary, output_path)
        else:
            print("\nFinal Summary:")
            print("=" * 60)
            print(summary)
            print("=" * 60)

        return summary

    except Exception as e:
        print(f"Error: {e}")
        return None


def main():
    """Main entry point."""
    import sys

    if len(sys.argv) > 1:
        # Command-line mode
        file_path = sys.argv[1]
        output_path = sys.argv[2] if len(sys.argv) > 2 else None
        max_length = int(sys.argv[3]) if len(sys.argv) > 3 else 200

        command_line_mode(file_path, output_path, max_length)
    else:
        # Interactive mode
        interactive_mode()


if __name__ == "__main__":
    main()
