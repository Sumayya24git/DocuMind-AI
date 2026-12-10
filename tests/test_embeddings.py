from src.embeddings import generate_embeddings


def test_generate_embeddings():

    texts = [
        "Artificial intelligence is useful.",
        "Machine learning helps computers learn."
    ]

    embeddings = generate_embeddings(texts)

    assert len(embeddings) == 2

    assert len(embeddings[0]) == 384

    assert len(embeddings[1]) == 384