import os
from pathlib import Path 
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
my_groq_api_key = os.getenv("DEV_GROK_API_KEY")

if not my_groq_api_key:
    raise ValueError("my_groq_api_key NOT FOUND")

client = Groq(api_key = my_groq_api_key)
model = "openai/gpt-oss-120b"

role = "user"
prompt = "Suggest a name for my clothing company"

message = {
    "role": role,
    "content": prompt
}

message_system = {
    "role": "system",
    "content": "You are a brand manager who suggests name for my clothing company. name should be in one word"
}

messages = [ message_system, message ]
# Temperature is by default is 0, range is [0, 2]
response = client.chat.completions.create(model=model, messages=messages, temperature=1)

print(response)

print("###########----------###########")

print(response.choices[0].message.content)

