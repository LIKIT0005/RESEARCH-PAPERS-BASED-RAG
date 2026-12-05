from langchain_community.document_loaders import DirectoryLoader,PyPDFLoader

def loader():
    directoryload = DirectoryLoader(
        path ="D:\\QUANTUM-RAG\\LiteratureSurvey",
        glob= '**/*.pdf',
        loader_cls=PyPDFLoader
    )
    document = directoryload.load()
    
    return document



    
