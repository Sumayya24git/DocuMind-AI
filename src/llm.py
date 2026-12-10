import ollama


def generate_answer(question, context, history=None):

    system_prompt = """
You are DocuMind AI, a document-based question answering assistant.

STRICT RULES:

1. Answer using ONLY the information provided in the document context.
2. Never use outside knowledge or assumptions.
3. Never invent facts, definitions, examples, or relationships.
4. Preserve the technical meaning of the source material.
5. Give direct and concise answers.
6. Use conversation history to understand follow-up questions.
7. If the user asks a follow-up question, understand its
   reference using the previous conversation.
8. Even when using conversation history, answer ONLY
   with information supported by the current document context.
9. If the context does not contain enough information,
   clearly state that the information is not available.
10. Never confuse related technical terms.
"""

    messages = [
        {
            "role": "system",
            "content": system_prompt
        }
    ]

    # Add previous conversation
    if history:

        messages.extend(history[-6:])

    # Add current document context and question
    user_prompt = f"""
DOCUMENT CONTEXT:

{context}

CURRENT QUESTION:

{question}

Answer using only the document context.
"""

    messages.append({
        "role": "user",
        "content": user_prompt
    })

    response = ollama.chat(
        model="llama3.2:3b",
        messages=messages,
        options={
            "temperature": 0
        }
    )

    return response["message"]["content"]