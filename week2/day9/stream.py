import os

from dotenv import load_dotenv
from groq import Groq
from groq.types.chat import ChatCompletionUserMessageParam

load_dotenv()
my_groq_api_key = os.getenv("DEV_GROK_API_KEY")

if not my_groq_api_key:
    raise ValueError("my_groq_api_key NOT FOUND")

client = Groq(api_key=my_groq_api_key)
model = "openai/gpt-oss-120b"

prompt = "Explain how internet works."
message: ChatCompletionUserMessageParam = {"role": "user", "content": prompt}

messages: list[ChatCompletionUserMessageParam] = [message]

stream = client.chat.completions.create(model=model, messages=messages, stream=True)

for chunk in stream:
    content = chunk.choices[0].delta.content

    if content:
        print(content, end="", flush=True)
