import chromadb
from config import CHROMA_DB_PATH


client = chromadb.PersistentClient(path=CHROMA_DB_PATH)


def create_collection(name="pdf_documents"):

    collection = client.get_or_create_collection(
        name=name
    )

    return collection


def add_documents(
    texts,
    embeddings,
    metadatas,
    collection_name="pdf_documents"
):

    collection = create_collection(collection_name)

    existing_ids = collection.get()["ids"]

    if existing_ids:
        collection.delete(ids=existing_ids)

    collection.add(
        documents=texts,
        embeddings=embeddings,
        metadatas=metadatas,
        ids=[f"doc_{i}" for i in range(len(texts))]
    )

    return collection


def search_documents(
    question_embedding,
    n_results=5,
    collection_name="pdf_documents"
):

    collection = create_collection(collection_name)

    total_documents = collection.count()

    if total_documents == 0:
        return {
            "documents": [[]],
            "metadatas": [[]],
            "distances": [[]]
        }

    results = collection.query(
        query_embeddings=[question_embedding],
        n_results=min(n_results, total_documents),
        include=[
            "documents",
            "metadatas",
            "distances"
        ]
    )

    return results


def filter_relevant_chunks(results, max_distance=0.9):

    relevant_chunks = []

    documents = results["documents"][0]
    metadatas = results["metadatas"][0]
    distances = results["distances"][0]

    for document, metadata, distance in zip(
        documents,
        metadatas,
        distances
    ):

        if distance <= max_distance:

            relevant_chunks.append({
                "text": document,
                "metadata": metadata,
                "distance": distance
            })

    return relevant_chunks