# Claude File Summarizer

A CLI that uses Claude LLM to summarize a file. It streams the summary to the terminal and supports writing the summary in bullet points.

## What it does

It reads a text file as the argument, uses Claude Opus 4.8 to summarize the contents, and prints a summary. It accepts a `--bullets` flag for bullet-point output instead of a paragraph.

## Setup

Prerequisites: Python 3.13 and [uv](https://docs.astral.sh/uv/).

```bash
# 1. Install dependencies
uv sync

# 2. Add your Anthropic API key
#    Copy the example env file and fill in your key
cp .env.example .env
#    then edit .env and set ANTHROPIC_API_KEY=your-key
```

Get an API key from the [Anthropic Console](https://console.anthropic.com/).

## Usage

```bash
# Paragraph summary
uv run summarize.py sample.txt

# Bullet-point summary
uv run summarize.py sample.txt --bullets
```

## How it works

It reads the file provided with Python, sends the text to Claude (Opus 4.8) with a summarization prompt, and streams the
response token-by-token. The Anthropic API key is loaded from .env and never committed.
