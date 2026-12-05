from langchain_ollama import OllamaEmbeddings
from .text_loader import splitter

def embedding():
    content = splitter()
    embedding_model = OllamaEmbeddings(model="nomic-embed-text")
    
    texts = [doc.page_content for doc in content]
    
    vectors = embedding_model.embed_documents(texts)   
    
    return vectors,content


if __name__ == "__main__":
    vectors = embedding()
    
    # print(f" total vectors = {len(vectors)}")
    
    # for vector in (vectors[:5]):
    #     print("Dimensions:", len(vector))
    #     print(vector[:5])

    

