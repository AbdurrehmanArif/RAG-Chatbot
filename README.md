# 📄 Document Question Answering System (RAG)

## 🚀 Overview

This project implements a **Document Question Answering API** using **FastAPI** and a **Large Language Model (LLM)**. The system allows users to upload documents and later ask questions related to the content of those documents.  

Instead of sending questions directly to the LLM, the backend first retrieves the most relevant parts of the document and sends them as context to the model. This approach is called **Retrieval-Augmented Generation (RAG)** and helps reduce hallucinations while improving answer accuracy.

---

## 🧠 System Workflow


User uploads document
↓
Backend extracts text
↓
Text is split into smaller chunks
↓
Chunks are converted into embeddings
↓
Embeddings stored in vector database
↓
User asks question
↓
Question converted to embedding
↓
Vector database finds similar chunks
↓
Relevant chunks + question sent to LLM
↓
LLM generates final answer
↓
Answer returned to user


---

## 📦 Features

1. **Document Upload**
   - Supports `.pdf` and `.txt` files.
   - Automatically extracts and splits text into chunks.
   - Converts chunks into embeddings for semantic search.
   - Stores embeddings in a vector database (Chroma/FAISS).

2. **Question Answering**
   - Accepts user questions related to uploaded documents.
   - Retrieves relevant chunks from vector database.
   - Generates answers using LLM (Google Gemini) with context.

3. **RAG-Powered Responses**
   - Ensures answers are based only on uploaded documents.
   - Reduces hallucinations and improves accuracy.

---

## 📂 Project Structure


rag_project/
├── app/
│ ├── main.py # FastAPI app initialization
│ ├── routes.py # API endpoints
│ ├── schemas.py # Pydantic request/response models
│ ├── rag_service.py # Core RAG logic
│ ├── document_loader.py # Document reading and chunking
│ ├── embedding_service.py # Text embeddings generation
│ ├── vector_store.py # Vector database integration
├── data/ # Uploaded documents and storage
├── .env # Environment variables (API keys)
├── requirements.txt # Python dependencies
└── README.md


---

## ⚙️ Installation

1. Clone the repository:
```bash
git clone <your-repo-url>
cd rag_project

Create a virtual environment and activate it:

python -m venv venv
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate

Install dependencies:

pip install -r requirements.txt

Create a .env file with your credentials:

Google_Gemini_Api_Key=your_key_here
HF_TOKEN=your_huggingface_token_here
🚀 Running the API

Start the FastAPI server:

uvicorn app.main:app --reload

Open Swagger UI at http://127.0.0.1:8000/docs
 to test the endpoints interactively.

🔗 API Endpoints
1️⃣ Upload Document

POST /upload-document

Upload .pdf or .txt document.

Example response:

{
  "message": "Document uploaded and processed successfully",
  "total_chunks": 120
}
2️⃣ Ask Question About Document

POST /ask-document

Ask a question related to the uploaded document.

Request example:

{
  "question": "What is reinforcement learning?"
}

Response example:

{
  "answer": "According to the document, reinforcement learning is a machine learning approach where an agent learns by interacting with an environment and receiving rewards or penalties."
}
🛠 Document Processing

Text Extraction

PDFs: PyPDF2 or pdfplumber

TXT files: standard Python file reading

Text Chunking

Split into chunks of 300–500 characters

Enables efficient retrieval for LLM

Embeddings Generation

Hugging Face or OpenAI embeddings

Each chunk converted into vector representation

Vector Database

Stores embeddings for similarity search

Tools: Chroma or FAISS

⚠️ Notes

Ensure .env contains all API keys.

Deprecated packages (e.g., google.generativeai) are replaced with google.genai.

FastAPI does not define a root / route by default. Use /docs for testing.

Hugging Face unauthenticated requests may be slow; set HF_TOKEN.

🧪 Testing Scenarios

Upload valid document

Upload unsupported file format

Ask question before document upload

Ask unrelated questions

Large document processing

Empty question request

📖 References

FastAPI Documentation

Chroma Vector Database

FAISS: Facebook AI Similarity Search

Google Gemini


---

This README includes **everything from project overview, workflow, features, setup, API endpoints, document processing, notes, testing, and references**—ready to be pushed to GitHub.  

If you want, I can also make a **GitHub-ready version with badges, one-liner usage examples, and curl commands** so it looks even more professional.  

Do you want me to do that next?
