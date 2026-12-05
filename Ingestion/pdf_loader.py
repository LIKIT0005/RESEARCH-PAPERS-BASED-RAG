from langchain_community.document_loaders import DirectoryLoader,PyPDFLoader


directoryload = DirectoryLoader(
    path ="D:\\QUANTUM-RAG\\LiteratureSurvey",
    glob= "**.pdf"
    loader_cls=PyPDFLoader()
)