# RAG PDF Summarizer

Chat with your PDFs using RAG (Retrieval Augmented Generation) powered by Groq LLM and FAISS vector store.

## Backend
- FastAPI server (`backend/main.py`)
- PDF upload, chunking, embedding with HuggingFace, vector store
- Query answering with Llama 3.1 via Groq

## Frontend
- Streamlit app (`frontend/app.py`)
- Upload PDF, process, chat interface

## Setup
1. `pip install -r requirements.txt`
2. Create `.env` with `GROQ_API_KEY=your_key`
3. Backend: `uvicorn backend.main:app --reload` (port 8000)
4. Frontend: `streamlit run frontend/app.py`

## Files
- Exclude temp PDFs via .gitignore
# ragpdfsummerizer
