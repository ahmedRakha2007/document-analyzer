import streamlit as st

from pdf_extractor import extract_pdf_text
from docx_extractor import extract_docx_text
from summarizer import summarize_text
from headings import extract_headings
from semantic_search import semantic_search

st.title("Intelligent Document Analyzer")

uploaded_file = st.file_uploader(
    "Upload PDF or DOCX",
    type=["pdf", "docx"]
)

if uploaded_file:

    text = ""

    if uploaded_file.name.endswith(".pdf"):
        text = extract_pdf_text(uploaded_file)

    elif uploaded_file.name.endswith(".docx"):
        text = extract_docx_text(uploaded_file)

    st.subheader("Document Summary")

    summary = summarize_text(text)

    st.write(summary)

    st.subheader("Headings")

    headings = extract_headings(text)

    for heading in headings:
        st.write("- ", heading)

    st.subheader("Semantic Search")

    query = st.text_input(
        "Search inside document"
    )

    if query:

        results = semantic_search(query, text)

        for paragraph, score in results:

            st.write("Score:", round(score, 2))
            st.write(paragraph)
            st.write("------")