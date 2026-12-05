from .embedding import embedding
from langchain_community.vectorstores import FAISS
from langchain_ollama import OllamaEmbeddings


def vector_store():
    vectors,chunks = embedding()
    
    embedding_model = OllamaEmbeddings(model="nomic-embed-text")
    
    text_embedding= [(doc.page_content , vector)for doc,vector in zip(chunks,vectors)]
    
    
    db = FAISS.from_embeddings(
        text_embeddings=text_embedding,
        embedding=embedding_model,
        metadatas=[doc.metadata for doc in chunks]    
    )
    
    db.save_local(r"D:\QUANTUM-RAG\embeddingdatabase")
    
    return db

if __name__ == "__main__":
    db = vector_store()
    # print("db sucess")