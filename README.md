# 📚 Multi-PDF AI Research Assistant

An AI-powered conversational RAG (Retrieval-Augmented Generation) application that allows users to upload multiple PDF documents and ask questions interactively using semantic search, vector databases, and Large Language Models (LLMs).

---

# 🚀 Features

- 📄 Multi-PDF upload support
- 💬 Conversational chat memory
- 🔍 Semantic search using embeddings
- 🧠 Context-aware question answering
- 📚 Source citations with page references
- ⚡ FAISS vector database integration
- 🤖 Groq LLM integration
- 🧩 HuggingFace local embeddings
- 🎨 Streamlit interactive UI
- 🛡️ Hallucination reduction using grounded context

---

# 🛠️ Tech Stack

## Frontend
- Streamlit

## Backend / AI
- Python
- LangChain
- FAISS
- HuggingFace Embeddings
- Groq API
- PyPDF

---

# 🧠 How It Works

```text
User Uploads PDFs
        ↓
PDF Text Extraction
        ↓
Document Chunking
        ↓
Embedding Generation
        ↓
FAISS Vector Storage
        ↓
Semantic Similarity Search
        ↓
Relevant Context Retrieval
        ↓
LLM Response Generation
        ↓
Answer with Source Citations
```

---

# 📂 Project Structure

```text
multi-pdf-rag/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── .env
```

---

# ⚙️ Installation

## 1. Clone Repository

```bash
git clone https://github.com/your-username/multi-pdf-rag-assistant.git

cd multi-pdf-rag-assistant
```

---

## 2. Create Virtual Environment

### Using uv

```bash
uv venv
```

Activate environment:

### Windows

```bash
.venv\Scripts\activate
```

---

## 3. Install Dependencies

```bash
uv pip install -r requirements.txt
```

---

# 🔑 Environment Variables

Create a `.env` file in the root directory:

```env
GROQ_API_KEY=your_api_key_here
```

---

# ▶️ Run Application

```bash
streamlit run app.py
```

---

# 💡 Example Questions

- What is the difference between generative and discriminative models?
- Explain Monte Carlo and MCMC methods.
- What are the limitations of GANs?
- Compare Naive Bayes and Logistic Regression.
- Explain likelihood using a coin toss example.

---

# 🔥 Key Concepts Implemented

- Retrieval-Augmented Generation (RAG)
- Semantic Search
- Embeddings
- Vector Databases
- Conversational Memory
- Prompt Engineering
- Source Attribution
- Context Retrieval
- Similarity Search

---

# ⚠️ Challenges Faced

- LangChain dependency changes
- Deprecated model APIs
- PDF extraction noise
- Retrieval quality optimization
- Prompt engineering improvements
- Managing hallucinations in responses

---

# 📈 Future Improvements

- Persistent FAISS storage
- Hybrid search (BM25 + Vector Search)
- Reranking pipelines
- Authentication system
- Streaming responses
- Multi-modal support
- PDF summarization mode
- Cloud deployment
- Response caching

---

# 📸 Screenshots

_Add screenshots of your application here._

---

# 👨‍💻 Author

## Mohammad Abdul Sami

AI & NLP Enthusiast  
Focused on Generative AI, RAG Systems, NLP, and LLM Applications.

---

# ⭐ If You Like This Project

Give it a star on GitHub and feel free to contribute.
