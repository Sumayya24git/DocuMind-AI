
from src.text_splitter import split_text


def test_split_text():

    text = "A" * 1200

    chunks = split_text(text)

    assert len(chunks) > 1

    assert len(chunks[0]) == 800

    assert len(chunks[1]) == 550

    assert chunks[0][-150:] == chunks[1][:150]
