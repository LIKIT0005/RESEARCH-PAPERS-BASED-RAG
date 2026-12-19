from langchain_ollama import OllamaEmbeddings
from Ingestion.vector_store import vector_store
from langchain_ollama import OllamaEmbeddings 
from langchain_community.vectorstores import FAISS
def query():
    question = input("ASK FROM THE 7 QUANTUM SAMPLE PAPERS :- ")
        
    # embeddingmodel = OllamaEmbeddings(model = "nomic-embed-text")
    
    # embedded_query = embeddingmodel.embed_query(question) 
    
    return question


def retriever():
    embedding_model =  OllamaEmbeddings("nomic-embed-text")
    
    # allow_dangerous_deserialization this is used to reconstruct the mapping between vectors and corresponding chunks 
    db =FAISS .load_local(r"D:\QUANTUM-RAG\embeddingdatabase",embedding_model,allow_dangerous_deserialization=True)
    
    
    question = query()
    
    context_retriver = db.as_retriever(
        search_type = "mmr",
        kwargs={"k":10,"lambdamult":0.5}
    )
    
    context = context_retriver.invoke(question) 
    
    for doc in context:
        print(f"metadata :-{doc.metadata.get("source")}")
        print("Page:", doc.metadata.get("page_label"))
        print("Context:", doc.page_content)
        
    # return context

if __name__ == "__main__":
     retriever()
    

    
    