from langchain_ollama import OllamaEmbeddings
from langchain_ollama import OllamaEmbeddings 
from langchain_community.vectorstores import FAISS
def query():
    question = input("ASK FROM THE 7 QUANTUM SAMPLE PAPERS :- ")
    return question


def retriever(question):
    embedding_model =  OllamaEmbeddings(model="nomic-embed-text")
    
    # allow_dangerous_deserialization this is used to reconstruct the mapping between vectors and corresponding chunks 
    db =FAISS .load_local(r"D:\QUANTUM-RAG\embeddingdatabase",embedding_model,allow_dangerous_deserialization=True)
    
    
    question = query()
    
    context_retriver = db.as_retriever(
        search_type = "mmr",
        kwargs={"k":10,"lambda_mult":0.5,"search_k":20}
    )
    
    context = context_retriver.invoke(question) 
    
    # for doc in context:
    #     print("metadata:-",doc.metadata.get("source"))
    #     print("Page:", doc.metadata.get("page_label"))
    #     print("Context:", doc.page_content)
        
    return context

if __name__ == "__main__":
     retriever()
    

    
    