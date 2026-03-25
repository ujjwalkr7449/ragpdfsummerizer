import streamlit as st
import requests

st.set_page_config(page_title="Chat with PDF", layout="wide")

st.title("📄 Chat with PDF (RAG + Groq)")

# session memory for chat
if "messages" not in st.session_state:
    st.session_state.messages = []

# PDF Upload
pdf = st.file_uploader("Upload PDF", type="pdf")

if pdf:
    if st.button("Process PDF"):
        res = requests.post(
            "http://127.0.0.1:8000/upload_pdf",
            files={"file": (pdf.name, pdf.getvalue(), "application/pdf")}
        )
        st.success(res.json()["message"])

# show chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# user question input
question = st.chat_input("Ask anything from PDF...")

if question:

    # show user message
    st.session_state.messages.append({"role": "user", "content": question})

    with st.chat_message("user"):
        st.write(question)

    # call backend
    res = requests.post(
        "http://127.0.0.1:8000/ask",
        data={"question": question}
    )

    answer = res.json()["answer"]

    # show assistant message
    st.session_state.messages.append({"role": "assistant", "content": answer})

    with st.chat_message("assistant"):
        st.write(answer)