# DocuMind AI – PDF Question Answering Assistant

An AI-powered application that allows users to upload PDF documents and ask questions about their content. The application uses Retrieval-Augmented Generation (RAG) to retrieve relevant information and generate context-based answers using a locally running Large Language Model.

- ## 📸 Project Screenshots

### Dashboard
![Dashboard](assets/dashboard.png)

### PDF Upload
![PDF Upload](assets/upload.png)

### AI Chat
![AI Chat](assets/assetsai_chat.png)



## Features

- Upload PDF documents through a Streamlit interface.
- Extract text from PDF pages.
- Split extracted text into smaller overlapping chunks.
- Generate semantic embeddings using Sentence Transformers.
- Store and retrieve document embeddings using ChromaDB.
- Perform similarity-based search to find relevant information.
- Generate answers using a locally running LLM through Ollama.
- Display source document names and page references.
- Show retrieved context and retrieval distances.
- Reject questions when sufficiently relevant information is unavailable.
- Preserve processed PDF data during Streamlit reruns.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application interface |
| ChromaDB | Vector database |
| Sentence Transformers | Text embedding generation |
| Ollama | Local LLM execution |
| Llama 3.2 (3B) | Answer generation |
| PyPDF | PDF text extraction |
| Pytest | Automated testing |

## How It Works

The application follows a Retrieval-Augmented Generation (RAG) pipeline.

1. **PDF Upload:** User uploads a PDF document.
2. **Text Extraction:** PyPDF extracts text from individual pages.
3. **Text Chunking:** Extracted text is divided into smaller overlapping chunks.
4. **Embedding Generation:** Sentence Transformers converts text chunks into numerical embeddings.
5. **Vector Storage:** ChromaDB stores document chunks, embeddings and metadata.
6. **Question Processing:** The user's question is converted into an embedding.
7. **Similarity Search:** ChromaDB retrieves relevant document chunks.
8. **Answer Generation:** Ollama uses the retrieved context to generate an answer.
9. **Source References:** The application displays the source PDF and relevant page numbers.

## Project Architecture

```text
AI_PDF_ASSISTANT/
│
├── app.py
├── config.py
├── logger.py
├── requirements.txt
├── README.md
│
├── src/
│   ├── embeddings.py
│   ├── llm.py
│   ├── pdf_processor.py
│   ├── text_splitter.py
│   └── vector_store.py
│
├── prompts/
│   └── system_prompt.txt
│
├── tests/
│   ├── test_embeddings.py
│   ├── test_llm.py
│   ├── test_pdf_processor.py
│   ├── test_text_splitter.py
│   └── test_vector_store.py
│
├── docs/
│   └── ARCHITECTURE.md
│
├── utils/
└── assets/
```

## Installation and Setup

### 1. Clone the repository

git clone https://github.com/Sumayya24git/DocuMind-AI.git
cd DocuMind-AI

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Install and configure Ollama

Install Ollama and download the model:

```bash
ollama pull llama3.2:3b
```

### 6. Run the application

```bash
streamlit run app.py
```

Open the local Streamlit URL displayed in the terminal.

## Running Tests

Run the automated test suite:

```bash
python -m pytest -v -p no:cacheprovider
```

Current test status: **5 core module tests passed.**

## Current Limitations

- Supports one active PDF document at a time.
- Works best with text-based PDFs.
- Scanned PDFs requiring OCR are not currently supported.
- Answer quality depends on document quality and retrieved context.
- Local model performance depends on available system resources.

## Future Improvements

- Support multiple PDF documents simultaneously.
- Add OCR support for scanned PDFs.
- Improve retrieval accuracy.
- Add conversation history.
- Implement advanced document filtering.
- Improve evaluation of answer accuracy and retrieval quality.

- ## Project Status

Under Development.

Built as a hands-on project to explore Generative AI, Retrieval-Augmented Generation, semantic search and local Large Language Models.



