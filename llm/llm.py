from langchain_ollama import ChatOllama
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from retrival.query import retriever


parser = StrOutputParser()
template = PromptTemplate(
   template = """
    you are a reserch assistant answer from the given context and if you dont know then  say " i dont know " or " context insufficient "
    
    {context}
    question = {question}
    """,
    input_variables=["context", "question"]
)

llm = ChatOllama(model = "llama3.2")

chain = template|llm|parser
def generate_answer(question):
    
    context_docs = retriever(question)
    
    context = "\n\n".join(
        doc.page_content for doc in context_docs
    )

    response = chain.invoke({
        "context": context,
        "question": question
    })

    return context,response

