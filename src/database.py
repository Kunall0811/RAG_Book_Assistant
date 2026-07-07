# (Handles PDF → chunks → embeddings → DB)

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import Chroma


def create_vector_database(file_path: str):
    loader = PyPDFLoader(file_path)
    docs = loader.load()

    # add page metadata (small improvement)
    for i, doc in enumerate(docs):
        doc.metadata["page"] = i + 1

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    chunks = splitter.split_documents(docs)

    embeddings = OpenAIEmbeddings()

    vectorstore = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory="chroma_db"
    )

    vectorstore.persist()