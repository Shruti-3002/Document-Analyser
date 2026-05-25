# PDF QA Chatbot — Claude Notes

## Project Overview
A Streamlit-based PDF question-answering chatbot using LangChain, OpenAI, and FAISS.

## Architecture
- `app.py` — Streamlit UI, orchestrates the pipeline
- `document.py` — PDF loading and text splitting
- `vectorstore.py` — FAISS vector store creation with OpenAI embeddings
- `qa_chain.py` — RetrievalQA chain using ChatOpenAI

## Environment
- Python 3.9
- OpenAI API key required in `.env`

## Run
```bash
streamlit run app.py
```
