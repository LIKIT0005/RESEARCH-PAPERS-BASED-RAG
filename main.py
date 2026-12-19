from retrival.query import query, retriever
from llm.llm import generate_answer
def main():
    
    question = query()
    
    context,response = generate_answer(
        question
    )

    # Step 3: Display answer
    print("\n========== ANSWER ==========")
    print(response)

    # Step 4: Display sources
    print("\n========== SOURCES ==========")

    for doc in context:
        print("Source:", doc.metadata.get("source"))
        print("Page:", doc.metadata.get("page_label"))


if __name__ == "__main__":
    main()