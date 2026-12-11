
from embedding.model import get_embedding_model

model = get_embedding_model()

sentences = [
    "Pakistan's economy is improving.",
    "Economic conditions in Pakistan are getting better.",
    "Pakistan cricket team won the match."
]

vectors = model.embed_documents(sentences)

similarity_ab = model.similarity(vectors[0], vectors[1])
similarity_ac = model.similarity(vectors[0], vectors[2])

print("A vs B:", similarity_ab)
print("A vs C:", similarity_ac)
