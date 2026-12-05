from pathlib import Path
import document
from .pdf_loader import loader
from .preprocessing import preprocessing
from langchain_text_splitters import RecursiveCharacterTextSplitter


def splitter():
    docs = loader()
    text = []
    splitter = RecursiveCharacterTextSplitter(
        chunk_size = 1000,
        chunk_overlap = 50
    )
    for doc in docs:
        doc.page_content = preprocessing(doc.page_content)
    text = splitter.split_documents((docs))
    return (text)


    
if __name__ == "__main__":
    chunks = splitter()
    
 
    print("Total chunks:", len(chunks))

    for  chunk in chunks[:5]:
        print(f"Metadata:", chunk.metadata)
        print("Content:", chunk.page_content[:300])
        
    
        
    

    



