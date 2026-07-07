import streamlit as st
from dotenv import load_dotenv
import tempfile
import os

from src.database import create_vector_database
from src.rag_pipeline import ask_question

load_dotenv()

st.set_page_config(page_title="RAG Book Assistant")

st.title("📚 RAG Book Assistant")
st.write("Upload a PDF and ask questions from the document")

uploaded_file = st.file_uploader("Upload a PDF book", type="pdf")

if uploaded_file:
    with tempfile.NamedTemporaryFile(delete=False) as tmp_file:
        tmp_file.write(uploaded_file.read())
        file_path = tmp_file.name

    st.success("PDF uploaded successfully!")

    if st.button("Create Vector Database"):
        if not os.path.exists("chroma_db"):
            with st.spinner("Processing document..."):
                create_vector_database(file_path)
            st.success("Vector database created!")
        else:
            st.warning("Database already exists")

# Query section
if os.path.exists("chroma_db"):
    st.divider()
    st.subheader("Ask Questions From the Book")

    query = st.text_input("Enter your question")

    if query:
        answer, docs = ask_question(query)

        st.write("### AI Answer")
        st.write(answer)

        # show sources (small improvement)
        st.write("### Sources")
        for doc in docs:
            st.write(doc.metadata)