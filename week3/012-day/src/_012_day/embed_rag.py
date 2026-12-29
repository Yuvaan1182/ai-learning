import numpy as np
from sentence_transformers import SentenceTransformer


def cosine_similarity(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))


model = SentenceTransformer("all-MiniLM-L6-v2")  # 384 size / features
text = "Machine learning is fun"

embedding = model.encode(text)

# print(embedding.shape)
# print("#########--------------#########")
# print(embedding[:10])

t1 = "There are 24 paid leaves"
t2 = "There are 24 killer days in a year"

e1 = model.encode(t1)
e2 = model.encode(t2)

# print(e1)
# print("#########--------------#########")
# print(e2)
print("##################")
print(cosine_similarity(e1, e2))
