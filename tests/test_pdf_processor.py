from src.pdf_processor import extract_text


def test_extract_text():

    result = extract_text("sample.pdf")

    assert isinstance(result, list)

    assert len(result) > 0

    assert "page" in result[0]

    assert "text" in result[0]