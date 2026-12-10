from src.vector_store import (
    create_collection,
    add_documents,
    search_documents
)

from src.embeddings import generate_embeddings


def test_vector_store():

    collection_name = "test_collection"

    texts = [
        "Python is a programming language.",
        "Artificial intelligence enables machines to learn."
    ]

    embeddings = generate_embeddings(texts)

    metadatas = [
        {"page": 1},
        {"page": 2}
    ]

    add_documents(
        texts,
        embeddings,
        metadatas,
        collection_name=collection_name
    )

    results = search_documents(
        embeddings[0],
        n_results=1,
        collection_name=collection_name
    )

    assert len(results["documents"][0]) == 1

    assert results["documents"][0][0] == texts[0]

    assert results["metadatas"][0][0]["page"] == 1