import os

import numpy as np
from dotenv import load_dotenv
from groq import Groq
from sentence_transformers import SentenceTransformer

load_dotenv()

# fetch api key from env
my_groq_api_key = os.getenv("DEV_GROK_API_KEY")

# checking api key exist in env
if not my_groq_api_key:
    raise ValueError("my_groq_api_key NOT FOUND")

# initializing models
client = Groq(api_key=my_groq_api_key)
groq_model = "openai/gpt-oss-120b"
embedding_model = SentenceTransformer("all-MiniLM-L6-v2")


# knowledge base
documents = [
    "Employees receive 24 days of paid leave per year.",
    "Employees work from office on Tuesday, Wednesday and Thursday.",
    "Monday and Friday are optinal Work from Home days",
    "Employees receive 3000rupees per month for gym reimbursement",
    "Employees can claim ruppess 2000 for home internet",
    "Employees have a 90 day notice period",
]

# knowledge embedding
document_embeddings = embedding_model.encode(documents)

# embedding queries
query = "How much vacation do I get?"
query_embedding = embedding_model.encode(query)


# embedding similarity checker
def cosine_similarity(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))


# Give the best matching document
def retrieve(query_embedding):
    scores = []

    for i, document_embedding in enumerate(document_embeddings):
        score = cosine_similarity(query_embedding, document_embedding)
        scores.append((score, documents[i]))

    scores.sort(reverse=True)

    return scores[0]


def ask_llm(question, context):
    system_prompt: str = f"""anwer in one line only. Answer only based on this context do not hallucinate. Context: {context}"""
    system_message = {"role": "system", "content": system_prompt}
    user_message = {"role": "user", "content": question}
    messages = [system_message, user_message]
    response = client.chat.completions.create(model=groq_model, messages=messages)
    answer = response.choices[0].message.content
    return answer


score, context = retrieve(query_embedding)

print(score, context)
answer = ask_llm(query, context)
print(answer)
