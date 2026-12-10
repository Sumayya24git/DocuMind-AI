
def split_text(text, chunk_size=800, overlap=150):

    chunks = []

    paragraphs = text.split("\n")

    current_chunk = ""

    for paragraph in paragraphs:

        paragraph = paragraph.strip()

        if not paragraph:
            continue

        # Handle paragraphs larger than chunk size
        if len(paragraph) > chunk_size:

            if current_chunk.strip():
                chunks.append(current_chunk.strip())
                current_chunk = ""

            start = 0

            while start < len(paragraph):

                end = start + chunk_size

                chunk = paragraph[start:end]

                if chunk.strip():
                    chunks.append(chunk)

                start += chunk_size - overlap

        elif len(current_chunk) + len(paragraph) + 1 <= chunk_size:

            current_chunk += paragraph + "\n"

        else:

            if current_chunk.strip():
                chunks.append(current_chunk.strip())

            current_chunk = paragraph

    if current_chunk.strip():
        chunks.append(current_chunk.strip())

    return chunks
