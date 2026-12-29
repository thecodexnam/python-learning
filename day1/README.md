# Day 1 - Groq Hello LLM

This Python project demonstrates how to call the Groq API using a simple
environment variable for authentication.

## Requirements

- Python 3.13+
- A Groq API key

## Setup

```powershell
cd week1/day1
uv sync
```

Create a `.env` file one level above this directory:

```text
GROQ_API_KEY=your_api_key
```

## Run

```powershell
uv run python main.py
uv run python hello_llm.py
```