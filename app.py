import streamlit as st
import hashlib

from src.pdf_processor import extract_text
from src.text_splitter import split_text
from src.embeddings import generate_embeddings

from src.vector_store import (
    add_documents,
    search_documents,
    filter_relevant_chunks
)

from src.llm import generate_answer
from config import TOP_K


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="DocuMind AI",
    page_icon="📚",
    layout="wide"
)


# ==========================================
# SESSION STATE
# ==========================================

defaults = {
    "chat_history": [],
    "processed_file_hash": None,
    "pages": [],
    "processed": False,
    "processed_file_name": None,
    "total_chunks": 0,
    "selected_page": "🏠 Dashboard"
}

for key, value in defaults.items():

    if key not in st.session_state:
        st.session_state[key] = value


# ==========================================
# CUSTOM DARK THEME
# ==========================================

st.markdown("""
<style>

.stApp {
    background-color: #0B1120;
    color: #E2E8F0;
}

[data-testid="stSidebar"] {
    background-color: #111827;
    border-right: 1px solid #263247;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

h1, h2, h3 {
    color: #F1F5F9 !important;
}

p, label {
    color: #CBD5E1;
}

.stButton > button {
    background-color: #2563EB;
    color: white;
    border: none;
    border-radius: 8px;
    font-weight: 600;
}

.stButton > button:hover {
    background-color: #1D4ED8;
    color: white;
}

.stTextInput input {
    background-color: #1E293B;
    color: white;
    border: 1px solid #334155;
    border-radius: 8px;
}

[data-testid="stExpander"] {
    background-color: #111827;
    border: 1px solid #263247;
    border-radius: 10px;
}

[data-testid="stFileUploader"] {
    background-color: #111827;
    border: 1px dashed #3B82F6;
    border-radius: 12px;
    padding: 15px;
}

[data-testid="stMetric"] {
    background-color: #111827;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #263247;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# SIDEBAR NAVIGATION
# ==========================================

with st.sidebar:

    st.markdown("# 📚 DocuMind AI")

    st.caption("Your Intelligent PDF Assistant")

    st.divider()

    st.markdown("### Navigation")

    page = st.radio(
        "Go to",
        [
            "🏠 Dashboard",
            "📄 Upload PDF",
            "💬 AI Chat",
            "📚 Document Library"
        ],
        key="selected_page",
        label_visibility="collapsed"
    )

    st.divider()

    st.markdown("### AI Status")

    st.success("🟢 Local AI Ready")

    st.caption("Powered by Ollama + ChromaDB")

    st.divider()

    st.caption("Version 1.0.0")


# ==========================================
# DASHBOARD
# ==========================================

if page == "🏠 Dashboard":

    st.title("Welcome to DocuMind AI 👋")

    st.write(
        "Your intelligent workspace for understanding "
        "and exploring PDF documents."
    )

    st.divider()

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "Documents Processed",
            1 if st.session_state.processed else 0
        )

    with col2:

        st.metric(
            "Total Pages",
            len(st.session_state.pages)
        )

    with col3:

        st.metric(
            "AI Model",
            "Llama 3.2"
        )

    st.divider()

    st.subheader("🚀 Get Started")

    card1, card2 = st.columns(2)

    with card1:

        st.markdown("### 📄 Upload Documents")

        st.write(
            "Upload your PDF and let AI understand "
            "its contents."
        )

        if st.button("Upload PDF", use_container_width=True):

            st.session_state.selected_page = "📄 Upload PDF"
            st.rerun()

    with card2:

        st.markdown("### 💬 Chat with AI")

        st.write(
            "Ask questions and get answers "
            "directly from your documents."
        )

        if st.button("Start Chat", use_container_width=True):

            st.session_state.selected_page = "💬 AI Chat"
            st.rerun()

    st.divider()

    st.subheader("📁 Recent Document")

    if st.session_state.processed:

        st.success(
            f"📄 {st.session_state.processed_file_name}"
        )

    else:

        st.info("No document uploaded yet.")


# ==========================================
# UPLOAD PDF
# ==========================================

elif page == "📄 Upload PDF":

    st.title("📄 Upload Your PDF")

    st.write(
        "Upload a document to extract information "
        "and make it searchable with AI."
    )

    st.divider()

    uploaded_file = st.file_uploader(
        "Choose a PDF document",
        type=["pdf"]
    )

    if uploaded_file is not None:

        file_bytes = uploaded_file.getvalue()

        file_hash = hashlib.md5(file_bytes).hexdigest()

        if file_hash != st.session_state.processed_file_hash:

            st.session_state.processed = False
            st.session_state.pages = []
            st.session_state.processed_file_name = None
            st.session_state.total_chunks = 0
            st.session_state.chat_history = []

        st.success(f"Selected: {uploaded_file.name}")

        if not st.session_state.processed:

            if st.button("🚀 Process PDF"):

                try:

                    with st.spinner("Processing your PDF..."):

                        uploaded_file.seek(0)

                        pages = extract_text(uploaded_file)

                        if pages:

                            chunks = []
                            metadatas = []

                            for pdf_page in pages:

                                page_chunks = split_text(
                                    pdf_page["text"]
                                )

                                for chunk in page_chunks:

                                    chunks.append(chunk)

                                    metadatas.append({
                                        "source": uploaded_file.name,
                                        "page": pdf_page["page"]
                                    })

                            if not chunks:

                                st.error(
                                    "No readable text chunks found."
                                )

                            else:

                                embeddings = generate_embeddings(chunks)

                                add_documents(
                                    texts=chunks,
                                    embeddings=embeddings,
                                    metadatas=metadatas
                                )

                                st.session_state.pages = pages

                                st.session_state.processed_file_hash = file_hash

                                st.session_state.processed_file_name = uploaded_file.name

                                st.session_state.total_chunks = len(chunks)

                                st.session_state.processed = True

                                st.session_state.chat_history = []

                                st.success(
                                    "PDF processed successfully! 🎉"
                                )

                                st.rerun()

                        else:

                            st.error(
                                "No readable text found in this PDF."
                            )

                except Exception as e:

                    st.error(
                        f"PDF processing failed: {str(e)}"
                    )

        else:

            st.success("✅ PDF is already processed!")

            col1, col2 = st.columns(2)

            with col1:

                st.metric(
                    "Total Pages",
                    len(st.session_state.pages)
                )

            with col2:

                st.metric(
                    "Total Chunks",
                    st.session_state.total_chunks
                )


# ==========================================
# AI CHAT
# ==========================================

elif page == "💬 AI Chat":

    st.title("💬 Chat with Your PDF")

    st.write(
        "Ask questions and get AI-generated answers "
        "based on your uploaded document."
    )

    st.divider()

    if not st.session_state.processed:

        st.warning(
            "Please upload and process a PDF first."
        )

    else:

        st.success(
            f"Active Document: "
            f"{st.session_state.processed_file_name}"
        )

        # Clear Chat

        if st.button("🗑️ Clear Chat"):

            st.session_state.chat_history = []
            st.rerun()

        st.divider()

        # Display Previous Messages

        for message in st.session_state.chat_history:

            with st.chat_message(message["role"]):

                st.markdown(message["content"])

                if message.get("sources"):

                    st.markdown("**📄 Source References**")

                    for source in message["sources"]:

                        st.write(
                            f"📄 {source['source']} — "
                            f"Page {source['page']}"
                        )

        # Question Form

        with st.form("question_form", clear_on_submit=True):

            question = st.text_input(
                "Ask your question",
                placeholder="What is this document about?"
            )

            submit = st.form_submit_button("Ask AI 🚀")

        if submit and question.strip():

            # Store Previous Conversation

            conversation_history = [
                {
                    "role": message["role"],
                    "content": message["content"]
                }
                for message in st.session_state.chat_history
            ]

            previous_user_questions = [
                message["content"]
                for message in conversation_history
                if message["role"] == "user"
            ]

            # Save Current Question

            st.session_state.chat_history.append({
                "role": "user",
                "content": question
            })

            lower_question = question.lower().strip()

            history_answer = None

            # ======================================
            # CHAT HISTORY RECALL
            # ======================================

            if (
                "first question" in lower_question
                or "asked first" in lower_question
            ):

                if previous_user_questions:

                    history_answer = (
                        f"Your first question was: "
                        f"**{previous_user_questions[0]}**"
                    )

                else:

                    history_answer = (
                        "This is the first question in our conversation."
                    )

            elif (
                "previous question" in lower_question
                or "last question" in lower_question
            ):

                if previous_user_questions:

                    history_answer = (
                        f"Your previous question was: "
                        f"**{previous_user_questions[-1]}**"
                    )

            elif (
                "what did you answer" in lower_question
                or "your last answer" in lower_question
            ):

                previous_answers = [
                    message["content"]
                    for message in conversation_history
                    if message["role"] == "assistant"
                ]

                if previous_answers:

                    history_answer = (
                        "My previous answer was:\n\n"
                        + previous_answers[-1]
                    )

            # Return History Answer Directly

            if history_answer is not None:

                st.session_state.chat_history.append({
                    "role": "assistant",
                    "content": history_answer
                })

                st.rerun()

            # ======================================
            # PDF RETRIEVAL
            # ======================================

            try:

                retrieval_question = question

                if previous_user_questions:

                    retrieval_question = (
                        f"Previous question: "
                        f"{previous_user_questions[-1]}\n"
                        f"Follow-up question: {question}"
                    )

                with st.spinner("Searching your document..."):

                    question_embedding = generate_embeddings(
                        [retrieval_question]
                    )[0]

                    results = search_documents(
                        question_embedding,
                        n_results=TOP_K
                    )

                    relevant_chunks = filter_relevant_chunks(results)

                if not relevant_chunks:

                    answer = (
                        "No sufficiently relevant information "
                        "found in the PDF."
                    )

                    st.session_state.chat_history.append({
                        "role": "assistant",
                        "content": answer
                    })

                    st.rerun()

                retrieved_chunks = [
                    chunk["text"]
                    for chunk in relevant_chunks
                ]

                retrieved_pages = [
                    chunk["metadata"]
                    for chunk in relevant_chunks
                ]

                context = "\n\n".join(retrieved_chunks)

                # Generate AI Answer

                with st.spinner("AI is generating your answer..."):

                    answer = generate_answer(
                        question,
                        context,
                        conversation_history
                    )

                # Collect Unique Sources

                unique_pages = []
                seen_pages = set()

                for metadata in retrieved_pages:

                    reference = (
                        metadata["source"],
                        metadata["page"]
                    )

                    if reference not in seen_pages:

                        seen_pages.add(reference)

                        unique_pages.append({
                            "source": metadata["source"],
                            "page": metadata["page"]
                        })

                # Save Answer

                st.session_state.chat_history.append({
                    "role": "assistant",
                    "content": answer,
                    "sources": unique_pages
                })

                st.rerun()

            except Exception as e:

                st.error(
                    f"Something went wrong: {str(e)}"
                )


# ==========================================
# DOCUMENT LIBRARY
# ==========================================

elif page == "📚 Document Library":

    st.title("📚 Document Library")

    st.write(
        "View your currently processed PDF document."
    )

    st.divider()

    if st.session_state.processed:

        st.subheader("📄 Active Document")

        st.info(
            st.session_state.processed_file_name
        )

        col1, col2 = st.columns(2)

        with col1:

            st.metric(
                "Total Pages",
                len(st.session_state.pages)
            )

        with col2:

            st.metric(
                "Total Chunks",
                st.session_state.total_chunks
            )

        st.divider()

        st.subheader("📖 Extracted Text Preview")

        for pdf_page in st.session_state.pages:

            with st.expander(
                f"Page {pdf_page['page']}"
            ):

                st.write(pdf_page["text"])

    else:

        st.info(
            "Your document library is empty. "
            "Upload a PDF to get started."
        )