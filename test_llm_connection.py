from src.llm import generate_answer

question = "What is artificial intelligence?"

context = """
Artificial intelligence is a technology that enables
computers to perform tasks that normally require
human intelligence.
"""

answer = generate_answer(question, context)

print(answer)