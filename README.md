# PDF Q&A Assistant (RAG)

Upload a PDF and ask questions. Answers are generated from retrieved passages and cite their sources.

**Stack:** Python, Streamlit, ChromaDB, Gemini API

**Evaluation:** retrieval hit rate on N test questions, X% at chunk size 400 vs Y% at 800 (fill in from eval.py)

## Run locally
    pip install -r requirements.txt
    export GEMINI_API_KEY=your_key
    streamlit run app.py

**Live demo:** https://rag-pdf-assistant-kfzjv5yyipbrpwvwpzgtg2.streamlit.app
