# Setup Guide

## Prerequisites

- Python 3.11 or newer
- `uv` installed
- A Groq API key

## Configure the API key

Create a `.env` file at the repository level:

```text
GROQ_API_KEY=your_api_key
```

Never commit `.env` or your API key.

## Run a daily project

```powershell
cd day1
uv sync
uv run python hello_llm.py
```
