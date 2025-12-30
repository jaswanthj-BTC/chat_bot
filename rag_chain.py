
import os

import llm
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_groq import ChatGroq
from loaders import load_file
from logger import logger
from config import GROQ_API_KEY, GROQ_MODEL

INDEX_PATH = "faiss_index"

# Embeddings
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

vectorstore = None


def load_vectorstore():
    global vectorstore
    if os.path.exists(INDEX_PATH):
        vectorstore = FAISS.load_local(
            INDEX_PATH,
            embeddings,
            allow_dangerous_deserialization=True
        )
        logger.info("FAISS index loaded")
    else:
        vectorstore = None
        logger.info("No FAISS index found (normal LLM mode)")


def ingest_files(file_paths):
    global vectorstore
    documents = []

    for path in file_paths:
        documents.extend(load_file(path))

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=600,
        chunk_overlap=100
    )

    chunks = splitter.split_documents(documents)

    if vectorstore is None:
        vectorstore = FAISS.from_documents(chunks, embeddings)
    else:
        vectorstore.add_documents(chunks)

    vectorstore.save_local(INDEX_PATH)
    logger.info(f"Ingested {len(chunks)} chunks")


def get_llm(temperature=0.3):
    return ChatGroq(
        api_key=GROQ_API_KEY,
        model=GROQ_MODEL,
        temperature=temperature
    )


def normal_llm_answer(question, history=""):
    llm = get_llm(temperature=0.3)

    prompt = f"""
Conversation:
{history}

User question:
{question}
"""
    return llm.invoke(prompt).content


def rag_answer(question, history=""):
    # 🔹 No files uploaded → normal LLM
    if vectorstore is None:
        return normal_llm_answer(question, history)

    docs = vectorstore.similarity_search_with_score(question, k=4)

    # 🔹 Relevance filter
    relevant_docs = [d for d, score in docs if score < 0.8]

    if not relevant_docs:
        return normal_llm_answer(question, history)

    context = "\n\n".join(d.page_content for d in relevant_docs)

    llm = get_llm(temperature=0.2)

    prompt = f"""
You are a helpful assistant.

Answer using the context if relevant.
If context is insufficient, answer normally.

Context:
{context}

Conversation:
{history}

Question:
{question}
"""

    return llm.invoke(prompt).content


# Load existing index on startup
load_vectorstore()
