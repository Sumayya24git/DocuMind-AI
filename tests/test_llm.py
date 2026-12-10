
from src.llm import generate_answer


def test_generate_answer():

    question = "What is a candidate key?"

    context = """
    A minimal super key is called a candidate key.
    A candidate key can be a single column or
    a combination of multiple columns.
    """

    answer = generate_answer(question, context)

    assert isinstance(answer, str)
    assert len(answer) > 0
    assert "candidate key" in answer.lower()
