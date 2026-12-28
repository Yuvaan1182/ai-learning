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

# step : 1
knowledge_base = {
    "age": "The age of pratyush is 25 years",
    "net worth": "The net worth of pratyush is 2000",
}


# step : 2
def retrieve_info(question):
    question = question.lower()
    if "age" in question:
        return knowledge_base["age"]
    elif "net worth" in question:
        return knowledge_base["net worth"]
    else:
        return None


def ask_llm(question):
    context = retrieve_info(question)
    system_prompt: str = f"""anwer in one line only. Answer only based on this context do not hallucinate. Context: {context}"""
    system_message = {"role": "system", "content": system_prompt}
    user_message = {"role": "user", "content": question}
    messages = [system_message, user_message]
    response = client.chat.completions.create(model=model, messages=messages)
    answer = response.choices[0].message.content
    return answer


# problem now because of rigidity it not able to answer below question even provided knowledge_base
# Examples::
# 1.question: str = "how rich is pratyush?"
# 2. question: str = "What is age?" answer = The age is 25 years.

question: str = "What is age?"
print(ask_llm(question))
