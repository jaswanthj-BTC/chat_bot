
from langchain_community.vectorstores import FAISS
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import SentenceTransformerEmbeddings

def create_vectorstore(docs):
    """
    Chunk documents, create embeddings, store in FAISS
    """
    # Split docs into chunks
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )
    chunks = text_splitter.split_documents(docs)

    # Create embeddings
    embeddings = SentenceTransformerEmbeddings(
        model_name="all-MiniLM-L6-v2"
    )

    # Create FAISS vectorstore
    vectorstore = FAISS.from_documents(chunks, embeddings)
    return vectorstore
