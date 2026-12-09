"""Measures retrieval hit rate for different chunk sizes.
Usage: python eval.py your.pdf
Fill test_questions.json with 15-20 items: {"question": "...", "keyword": "..."}
keyword = a word/number that must appear in the passage that answers the question.
"""
import json
import sys
from rag import load_pdf, chunk_text, build_index, retrieve

text = load_pdf(sys.argv[1])
tests = json.load(open("test_questions.json"))

for size in [400, 800, 1200]:
    col = build_index(chunk_text(text, size=size))
    hits = sum(
        any(t["keyword"].lower() in p.lower() for p in retrieve(col, t["question"]))
        for t in tests
    )
    print(f"chunk size {size}: {hits}/{len(tests)} = {hits / len(tests):.0%}")
