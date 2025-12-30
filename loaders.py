

from langchain_community.document_loaders import (
    PyPDFLoader,
    TextLoader,
    UnstructuredHTMLLoader
)

def load_file(path):
    if path.endswith(".pdf"):
        return PyPDFLoader(path).load()
    elif path.endswith(".txt"):
        return TextLoader(path).load()
    elif path.endswith(".html"):
        return UnstructuredHTMLLoader(path).load()
    else:
        return []