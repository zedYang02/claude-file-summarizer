import argparse
import sys
from dotenv import load_dotenv
import anthropic

load_dotenv()

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Summarize a text file with Claude.")
    parser.add_argument("path", help="path to the text file to summarize")
    parser.add_argument("--bullets", action="store_true", help="summarize as bullet points")
    args = parser.parse_args()

    client = anthropic.Anthropic()
    if args.bullets:
        instruction = "Summarize the text below as 3–5 concise bullet points."
    else:
        instruction = "Summarize the text below in a single short paragraph."

    try:
        with open(args.path) as f:
            text = f.read()
    except FileNotFoundError:
        print(f"File not found at path: {args.path}")
        sys.exit(1)
    
    with client.messages.stream(
        model="claude-opus-4-8",
        max_tokens=1000,
        system="You are a precise summarizer. Be faithful to the source and do not add information.",
        messages=[
            {"role": "user", "content": f"{instruction}\n\n---\n\n{text}"},
        ],
    ) as stream:
        for chunk in stream.text_stream:
            print(chunk, end="", flush=True)
    # print(f"Read {len(text)} characters from {args.path}")