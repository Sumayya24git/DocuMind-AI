from sentence_transformers import SentenceTransformer


model = None


def load_model():
    global model

    if model is None:
        model = SentenceTransformer("all-MiniLM-L6-v2")

    return model


def generate_embeddings(texts):

    if not texts:
        return []

    embedding_model = load_model()

    embeddings = embedding_model.encode(texts)

    return embeddings.tolist()