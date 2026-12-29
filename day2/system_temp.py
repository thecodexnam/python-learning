import os
import sys
from pathlib import Path

from dotenv import load_dotenv
from groq import Groq

sys.stdout.reconfigure(encoding="utf-8")

env_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(env_path)

api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    raise RuntimeError(f"GROQ_API_KEY is missing; check {env_path}")

model = "openai/gpt-oss-20b"
role = "user"
prompt = "Suggest a only one digital marketing agency name for my business"

message_system = {
    "role": "system",
    "content": "You are a brand manager who suggests creative names for digital marketing agencies."
}

message = {
    "role": role,
    "content": prompt
}

messages = [message_system, message]

client = Groq(api_key=api_key)
response = client.chat.completions.create(
    model=model,
    messages=messages,
    temperature=1,
)

print(response.choices[0].message.content)
