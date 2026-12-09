import os
import chromadb
from pypdf import PdfReader
from google import genai

MODEL = "gemini-3.5-flash-lite"  # check Google AI Studio for the current model name


def load_pdf(file) -> str:
    reader = PdfReader(file)
    return "\n".join(page.extract_text() or "" for page in reader.pages)


def chunk_text(text: str, size: int = 800, overlap: int = 100) -> list[str]:
    chunks, start = [], 0
    while start < len(text):
        chunks.append(text[start:start + size])
        start += size - overlap
    return chunks


def build_index(chunks: list[str], name: str = "docs"):
    client = chromadb.EphemeralClient()
    try:
        client.delete_collection(name)
    except Exception:
        pass
    col = client.create_collection(name)
    col.add(documents=chunks, ids=[str(i) for i in range(len(chunks))])
    return col


def retrieve(col, question: str, k: int = 3) -> list[str]:
    res = col.query(query_texts=[question], n_results=k)
    return res["documents"][0]


def answer(question: str, passages: list[str]) -> str:
        key = os.environ.get("GEMINI_API_KEY")
    if not key:
        import streamlit as st
        key = st.secrets["GEMINI_API_KEY"]
    client = genai.Client(api_key=key)
    context = "\n\n".join(f"[{i + 1}] {p}" for i, p in enumerate(passages))
    prompt = (
        "Answer the question using ONLY the passages below. "
        "Cite passage numbers like [1]. If the answer is not there, say you don't know.\n\n"
        f"Passages:\n{context}\n\nQuestion: {question}"
    )
    return client.models.generate_content(model=MODEL, contents=prompt).text
