import streamlit as st
from rag import load_pdf, chunk_text, build_index, retrieve, answer

st.title("PDF Q&A Assistant")
st.caption("Upload a PDF, ask a question, get an answer with sources.")

file = st.file_uploader("Upload a PDF", type="pdf")
size = st.sidebar.slider("Chunk size", 200, 1500, 800, 100)

if file:
    if st.session_state.get("key") != (file.name, size):
        chunks = chunk_text(load_pdf(file), size=size)
        st.session_state.col = build_index(chunks)
        st.session_state.key = (file.name, size)
        st.success(f"Indexed {len(chunks)} chunks")

    q = st.text_input("Ask a question about the document")
    if q:
        passages = retrieve(st.session_state.col, q)
        st.write(answer(q, passages))
        with st.expander("Sources"):
            for i, p in enumerate(passages, 1):
                st.markdown(f"**[{i}]** {p}")
