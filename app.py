import streamlit as st
from pypdf import PdfReader
from dotenv import load_dotenv

from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_groq import ChatGroq
from langchain_core.documents import Document

# Load environment variables
load_dotenv()

# Streamlit page config
st.set_page_config(page_title="Multi-PDF AI Research Assistant")

st.title("📚 Multi-PDF AI Research Assistant")

# Initialize chat history
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Upload PDFs
uploaded_files = st.file_uploader(
    "Upload PDF files",
    type="pdf",
    accept_multiple_files=True
)

if uploaded_files:

    documents = []

    # Read PDFs
    with st.spinner("Processing PDFs..."):

        for pdf in uploaded_files:

            pdf_reader = PdfReader(pdf)

            for page_num, page in enumerate(pdf_reader.pages):

                text = page.extract_text()

                if text:

                    doc = Document(
                        page_content=text,
                        metadata={
                            "source": pdf.name,
                            "page": page_num + 1
                        }
                    )

                    documents.append(doc)

        # Split documents
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=800,
            chunk_overlap=100
        )

        split_docs = text_splitter.split_documents(documents)

        # Embeddings
        embeddings = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )

        # Vector DB
        vector_store = FAISS.from_documents(
            split_docs,
            embedding=embeddings
        )

    st.success("PDFs processed successfully!")

    # User question
    user_question = st.chat_input(
        "Ask a question about the PDFs"
    )

    if user_question:

        # Retrieve documents
        docs = vector_store.similarity_search(
            user_question,
            k=3
        )

        # Clean retrieved text
        context_parts = []

        for doc in docs:

            cleaned_text = (
                doc.page_content
                .replace("\n", " ")
                .strip()
            )

            context_parts.append(cleaned_text)

        context = "\n\n".join(context_parts)

        # Format previous chat history
        history = ""

        for chat in st.session_state.chat_history:

            history += f"""
User: {chat['question']}
Assistant: {chat['answer']}
"""

        # LLM
        llm = ChatGroq(
            model_name="llama-3.1-8b-instant",
            temperature=0.2
        )

        # Prompt with memory
        prompt = f"""
You are a helpful AI research assistant.

Use:
1. Previous conversation
2. Retrieved PDF context

to answer naturally and accurately.

Rules:
- Answer clearly
- Avoid repetition
- Ignore unrelated noisy text
- Use previous conversation when relevant
- If answer not found, say:
  "I could not find the answer in the uploaded PDFs."

Chat History:
{history}

PDF Context:
{context}

User Question:
{user_question}

Answer:
"""

        # Generate answer
        response = llm.invoke(prompt)

        answer = response.content

        # Save conversation
        st.session_state.chat_history.append({
            "question": user_question,
            "answer": answer
        })

    # Display chat history
    for chat in st.session_state.chat_history:

        with st.chat_message("user"):
            st.write(chat["question"])

        with st.chat_message("assistant"):
            st.write(chat["answer"])

    # Sources section
    if st.session_state.chat_history and user_question:

        st.subheader("Sources")

        for i, doc in enumerate(docs):

            source = doc.metadata.get(
                "source",
                "Unknown"
            )

            page = doc.metadata.get(
                "page",
                "Unknown"
            )

            with st.expander(
                f"Source {i+1} | {source} | Page {page}"
            ):

                st.write(doc.page_content)