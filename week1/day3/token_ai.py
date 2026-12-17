
import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

my_groq_api_key = os.getenv("DEV_GROK_API_KEY")

if not my_groq_api_key:
    raise ValueError("my_groq_api_key NOT FOUND")

client = Groq(api_key=my_groq_api_key)

model = "openai/gpt-oss-120b"

prompt1 = "Hi!"
# prompt2 = "Explain time travel in detail"
prompt2 = "Explain time travel in detail but under 100 words"
prompt3 = "Write a 1000 word essay on Machine Learning"

prompts = [prompt1, prompt2, prompt3]
role = "user"

for prompt in prompts:
    message = {
        "role": role,
        "content": prompt
    }
    messages = [message]
    response = client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=1,
        max_tokens = 50
    )

    usage = response.usage
    print(f"Prompt: {prompt} ---> your tokens: {usage.prompt_tokens} completion tokens: {usage.completion_tokens} total tokens: {usage.total_tokens} Finish Reason: {response.choices[0].finish_reason}")


# response = client.chat.completions.create(
#     model=model,
#     messages=messages,
#     temperature=1
# )

# print(response.choices[0].message.content)


# python ./token_ai.py 
# Prompt: Hi! ---> your tokens: 73 completion tokens: 46 total tokens: 119
# Prompt: Explain time travel in detail ---> your tokens: 76 completion tokens: 3024 total tokens: 3100
# Prompt: Write a 1000 word essay on Machine Learning ---> your tokens: 81 completion tokens: 2326 total tokens: 2407


# python ./token_ai.py
# Prompt: Hi! ---> your tokens: 73 completion tokens: 28 total tokens: 101
# Prompt: Explain time travel in detail but under 100 words ---> your tokens: 81 completion tokens: 677 total tokens: 758
# Prompt: Write a 1000 word essay on Machine Learning ---> your tokens: 81 completion tokens: 2215 total tokens: 2296


# python ./token_ai.py
# Prompt: Hi! ---> your tokens: 73 completion tokens: 43 total tokens: 116 Finish Reason: stop
# Prompt: Explain time travel in detail but under 100 words ---> your tokens: 81 completion tokens: 50 total tokens: 131 Finish Reason: length
# Prompt: Write a 1000 word essay on Machine Learning ---> your tokens: 81 completion tokens: 50 total tokens: 131 Finish Reason: length