# RAG Book Assistant

Upload a PDF and ask questions from the document using RAG.

## Features
- PDF upload
- Vector database (Chroma)
- Semantic search (MMR)
- LLM answers using Mistral

## Run Locally

### 1. Install dependencies
pip install -r requirements.txt

### 2. Add API keys
Create a `.env` file:
    OPENAI_API_KEY=your_key
    MISTRAL_API_KEY=your_key

### 3. Run Streamlit app
streamlit run app.py

### 4. CLI version
python main.py