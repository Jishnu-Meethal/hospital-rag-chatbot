from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from rag.loader import load_hospital_data

def create_vectorstore():
    docs = load_hospital_data()

    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

    vectorstore = FAISS.from_documents(docs, embeddings)

    vectorstore.save_local("rag/db")

    print("✅ Vectorstore created successfully!")