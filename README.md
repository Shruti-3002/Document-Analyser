# PDF QA Chatbot

A Streamlit app that lets you upload a PDF and ask questions about its content using OpenAI and LangChain.

## Setup

1. Clone the repo and install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Add your OpenAI API key to `.env`:
   ```
   OPENAI_API_KEY=your_openai_api_key_here
   ```

3. Run the app:
   ```bash
   streamlit run app.py
   ```

## Features
- Upload any PDF
- Automatic text extraction and chunking
- Semantic search via FAISS + OpenAI embeddings
- Conversational Q&A with chat history

## File Structure
```
├── app.py           # Streamlit UI
├── document.py      # PDF loading & splitting
├── vectorstore.py   # FAISS vector store
├── qa_chain.py      # LangChain QA chain
├── requirements.txt
├── .env             # API keys (not committed)
└── README.md
```
