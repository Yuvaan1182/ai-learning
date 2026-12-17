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

def llm_ans(prompt):
    message = {
        "role": "user",
        "content": prompt
    }

    messages = [message]
    response = client.chat.completions.create(model=model, messages=messages)
    ans = response.choices[0].message.content
    return ans

bad_prompt = """
This is a user complaint.
My laptop is not working
Classify this
"""

good_prompt = """
#Role
You are a support assistant at a mobile/laptop company

#Task
You have to classify the issue in category

#Constraints
You have to classify the issue in 3 categories namely billing, technical, return

#Output Format
Your answer should be in one word only, means it should be one of the categories defined.

#Example
For instance, if user complain says he wants a refund, then the category is Return.

#Fallback
If the issue is unrelated to any of the categories mentioned in constraints, then the answer
should be OTHERS

This is a user complaint.
My laptop is not working
Classify this
"""

print("bad prompt: ", llm_ans(bad_prompt))
print("good prompt: ", llm_ans(good_prompt))