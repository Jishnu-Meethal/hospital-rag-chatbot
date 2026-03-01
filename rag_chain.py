from langchain.chains import RetrievalQA
from rag.retriever import get_retriever
from rag.llm import load_llm

def get_qa_chain():
    retriever = get_retriever()
    llm = load_llm()

    qa_chain = RetrievalQA.from_chain_type(
        llm=llm,
        retriever=retriever,
        return_source_documents=True
    )
    return qa_chain