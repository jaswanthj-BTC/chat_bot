
from langchain_community.document_loaders import PyPDFLoader, TextLoader
from logger import logger

def load_documents(paths):
    docs = []
    for path in paths:
        if path.endswith(".pdf"):
            docs.extend(PyPDFLoader(path).load())
        elif path.endswith(".txt"):
            docs.extend(TextLoader(path).load())
    logger.info(f"Loaded {len(docs)} documents")
    return docs
