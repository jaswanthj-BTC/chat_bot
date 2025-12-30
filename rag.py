
# load_vectorstore()

import os
from langchain_community.vectorstores import FAISS
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import SentenceTransformerEmbeddings
from langchain_groq import ChatGroq
from loaders import load_file
from config import GROQ_API_KEY, GROQ_MODEL
from logger import logger

INDEX_PATH = "faiss_index"

embeddings = SentenceTransformerEmbeddings(
    model_name="all-MiniLM-L6-v2",
    cache_folder="./models"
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


def ingest_files(file_paths):
    global vectorstore

    documents = []
    for path in file_paths:
        docs = load_file(path)
        for d in docs:
            d.metadata["source"] = os.path.basename(path)
        documents.extend(docs)

    if not documents:
        raise ValueError("No valid documents loaded")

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


def normal_llm_answer(question, history=""):
    llm = ChatGroq(
        api_key=GROQ_API_KEY,
        model=GROQ_MODEL,
        temperature=0.3
    )
    return llm.invoke(f"{history}\nUser: {question}").content


# def rag_answer(question, history=""):
#     if vectorstore is None:
#         return normal_llm_answer(question, history)
#
#     docs = vectorstore.similarity_search_with_score(question, k=4)
#     relevant_docs = [d for d, score in docs if score < 0.8]
#
#     if not relevant_docs:
#         return normal_llm_answer(question, history)
#
#     context = "\n".join(d.page_content for d in relevant_docs)
#
#     llm = ChatGroq(
#         api_key=GROQ_API_KEY,
#         model=GROQ_MODEL,
#         temperature=0.2
#     )
#
#     prompt = f"""
# Context:
# {context}
#
# Conversation:
# {history}
#
# Question:
# {question}
# """
#     return llm.invoke(prompt).content

def rag_answer(question, history=""):
    if vectorstore is None:
        return normal_llm_answer(question, history)

    docs = vectorstore.similarity_search(question, k=4)

    if not docs:
        return normal_llm_answer(question, history)

    context = "\n\n".join(d.page_content for d in docs)

    llm = ChatGroq(
        api_key=GROQ_API_KEY,
        model=GROQ_MODEL,
        temperature=0.2
    )

    prompt = f"""
You are a helpful assistant.
Answer ONLY from the context if relevant.
If context is insufficient, answer normally.

Context:
{context}

Conversation:
{history}

Question:
{question}
"""
    return llm.invoke(prompt).content
load_vectorstore()
