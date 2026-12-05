from pathlib import Path
from langchain_community.document_loaders import DirectoryLoader,PyPDFLoader

def loader():
      document =[]
      directory = Path(r"D:\QUANTUM-RAG\LiteratureSurvey")
      for doc in directory.glob("**/*.pdf"):      
        try:
            # print(f"file name :- {doc.name}")
            loader = PyPDFLoader((doc))
            docs = loader.load()
                
            document.extend(docs)
        except Exception as e:
            print(f"pdf name : {doc.name} {e}")
        return document


    
