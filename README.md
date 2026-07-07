# 📚 RAG Book Assistant

---

## 📌 Overview

The **RAG Book Assistant** is an end-to-end **Generative AI application** that allows users to upload PDF documents and ask questions in natural language. The application leverages **Retrieval-Augmented Generation (RAG)** to retrieve relevant information from the uploaded document and generate accurate, context-aware answers using a Large Language Model (LLM).

Unlike traditional chatbots, the assistant answers **only from the uploaded document**, significantly reducing hallucinations and making it suitable for document-based question answering.

The application is built using **Python, Streamlit, LangChain, OpenAI Embeddings, Chroma Vector Database, and Mistral AI**.

---

## 🚀 Features

📄 Upload any PDF document

🤖 Ask questions in natural language

🧠 Context-aware answers using Retrieval-Augmented Generation (RAG)

📚 Semantic document search using vector embeddings

🔍 MMR (Maximal Marginal Relevance) retrieval for improved context diversity

📑 Source page references for answer verification

⚡ Fast vector search with ChromaDB

💻 Streamlit-based interactive user interface

🖥️ Command Line Interface (CLI) support

---

## 🧠 End-to-End RAG Workflow

### 📥 Document Upload

Users upload a PDF through the Streamlit interface.

---

### 📄 Document Loading

The uploaded document is processed using:

- PyPDFLoader

Each page is converted into LangChain Document objects with page metadata.

---

### ✂️ Text Chunking

Large documents are split into smaller overlapping chunks using:

- RecursiveCharacterTextSplitter

Configuration:

- Chunk Size: **1000**
- Chunk Overlap: **200**

This preserves context while improving retrieval accuracy.

---

### 🧠 Embedding Generation

Each text chunk is converted into dense vector embeddings using:

- OpenAI Embeddings

Embeddings capture semantic meaning, enabling intelligent similarity search rather than simple keyword matching.

---

### 🗂️ Vector Database

The generated embeddings are stored inside:

- Chroma Vector Database

The vector database stores:

- Text Chunks
- Embeddings
- Metadata (Page Numbers)

allowing efficient semantic retrieval.

---

### 🔍 Semantic Retrieval

When a user asks a question:

The query is embedded and searched against the vector database.

The application uses:

### Maximal Marginal Relevance (MMR)

instead of traditional similarity search.

Benefits include:

- Better diversity of retrieved chunks
- Reduced duplicate context
- Higher quality responses

Retriever Configuration:

- k = 4
- fetch_k = 10
- lambda_mult = 0.5

---

### 🤖 Large Language Model

The retrieved context and user question are passed to:

- Mistral Small LLM

through a carefully designed prompt.

The prompt instructs the model to:

- Answer only from the provided context
- Avoid hallucinations
- Respond with

> "I could not find the answer in the document."

when the information is unavailable.

---

### 📋 Answer Generation

The application returns:

- AI-generated answer
- Source page metadata

allowing users to verify the origin of the information.

---

## 🛠️ Tech Stack

### Programming

- Python

### AI Framework

- LangChain

### Document Processing

- PyPDFLoader

### Text Processing

- RecursiveCharacterTextSplitter

### Embeddings

- OpenAI Embeddings

### Vector Database

- ChromaDB

### Large Language Model

- Mistral AI

### Frontend

- Streamlit

### Environment

- Python Dotenv

---

## ⚙️ Project Architecture

```
                Upload PDF
                     │
                     ▼
                PyPDFLoader
                     │
                     ▼
      RecursiveCharacterTextSplitter
                     │
                     ▼
            OpenAI Embeddings
                     │
                     ▼
           Chroma Vector Database
                     │
                     ▼
               User Question
                     │
                     ▼
          Semantic Retrieval (MMR)
                     │
                     ▼
         Relevant Document Chunks
                     │
                     ▼
         Prompt + Context + Question
                     │
                     ▼
                Mistral LLM
                     │
                     ▼
             Generated Answer
                     │
                     ▼
          Streamlit User Interface
```

---

## 🔥 Key Features

✅ Retrieval-Augmented Generation (RAG)

✅ PDF Question Answering

✅ Semantic Search

✅ OpenAI Embeddings

✅ Chroma Vector Database

✅ Maximal Marginal Relevance (MMR) Retrieval

✅ Prompt Engineering

✅ Source Page References

✅ Interactive Streamlit Dashboard

✅ Command Line Version

---

## 📈 AI Concepts Covered

- Retrieval-Augmented Generation (RAG)
- LangChain
- Vector Databases
- Semantic Search
- Embeddings
- Prompt Engineering
- Large Language Models
- Document Question Answering
- Information Retrieval
- Context Injection

---

## 📂 Project Structure

```
RAG-Book-Assistant/
│
├── app.py                     # Streamlit Application
├── main.py                    # CLI Application
├── create_database.py         # Vector Database Creation Script
│
├── src/
│   ├── database.py            # PDF Processing & Vector DB
│   ├── rag_pipeline.py        # Retrieval & LLM Pipeline
│
├── chroma_db/                 # Chroma Vector Database
│
├── requirements.txt
├── README.md
├── .env
└── LICENSE
```

---

## ⚙️ How to Run Locally

```bash
## Clone Repository

git clone https://github.com/yourusername/RAG_Book_Assistant.git

## Navigate to project folder

cd RAG_Book_Assistant

## Create Virtual Environment

python -m venv venv

## Activate Virtual Environment

## Windows

venv\Scripts\activate

## Install Dependencies

pip install -r requirements.txt

# Create .env file

OPENAI_API_KEY=your_openai_key
MISTRAL_API_KEY=your_mistral_key

# Run Streamlit App

streamlit run app.py
```

---

### 📸 Application Preview

([Application Preview](screenshots/appln_preview.png))

---

### 📄 Upload PDF

([Upload PDF](screenshots/upload_pdf.png))

---

### 🤖 Ask Questions

([Question and Answer](screenshots/ques_ans.png))

---

## 💡 Business Applications

This project can be used for:

- Intelligent document search
- Research paper analysis
- Educational assistants
- Legal document analysis
- Company knowledge bases
- Policy document assistants
- Technical documentation search
- Enterprise document Q&A

---

## 📚 Learning Outcomes

Through this project, I learned:

- End-to-end Retrieval-Augmented Generation (RAG)
- LangChain framework
- Vector database implementation
- Semantic search using embeddings
- Document chunking strategies
- Prompt engineering
- Large Language Model integration
- Streamlit application development
- AI-powered document question answering
- Building production-style Generative AI applications

---

## 🔮 Future Improvements

💬 Multi-turn conversational memory

📚 Multiple PDF support

📂 Document management system

🔄 Hybrid Search (Keyword + Vector Search)

📑 Answer citations with highlighted text

🌍 Multi-language document support

📱 Responsive UI improvements

☁️ Docker & Cloud deployment

🔐 User Authentication

---

## 👨‍💻 Author

**Kunal Shelukar**

---

## 📜 License

This project is licensed under the MIT License.
