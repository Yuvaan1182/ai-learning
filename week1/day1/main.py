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
prompt = "Do you know Yuvaan Singh"

message = {
    "role": role,
    "content": prompt
}

messages = [message]

response = client.chat.completions.create(model=model, messages=messages)

print(response)

print("###########----------###########")

print(response.choices[0].message.content)

