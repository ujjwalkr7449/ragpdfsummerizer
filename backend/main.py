from fastapi import FastAPI, UploadFile, File, Form
from groq import Groq
from dotenv import load_dotenv
import os

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings

load_dotenv()

app = FastAPI()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

DB = None   # global vector store


@app.post("/upload_pdf")
async def upload_pdf(file: UploadFile = File(...)):
    global DB

    temp_path = "rag_temp.pdf"
    contents = await file.read()

    with open(temp_path, "wb") as f:
        f.write(contents)

    loader = PyPDFLoader(temp_path)
    docs = loader.load()

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=100
    )

    chunks = splitter.split_documents(docs)

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    DB = FAISS.from_documents(chunks, embeddings)

    return {"message": "PDF processed successfully"}
    

@app.post("/ask")
async def ask_question(question: str = Form(...)):
    global DB

    if DB is None:
        return {"answer": "Please upload PDF first"}

    docs = DB.similarity_search(question, k=3)

    context = "\n".join([d.page_content for d in docs])

    prompt = f"""
    Answer the question using the context below.

    Context:
    {context}

    Question:
    {question}
    """

    chat = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}],
    )

    answer = chat.choices[0].message.content

    return {"answer": answer}