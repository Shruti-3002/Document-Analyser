from langchain_groq import ChatGroq
from langchain.chains import RetrievalQA
import os

def get_answer(vectorstore, question):
    llm = ChatGroq(
        model="llama-3.1-8b-instant",
        groq_api_key=os.getenv("GROQ_API_KEY"),
        temperature=0
    )
    chain = RetrievalQA.from_chain_type(
        llm=llm,
        retriever=vectorstore.as_retriever()
    )
    return chain.run(question)
