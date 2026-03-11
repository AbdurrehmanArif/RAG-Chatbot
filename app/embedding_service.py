from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-l6-v2")


def create_embedding(texts):
    return model.encode(texts).tolist()

