from loader import load_pdf, split_documents
from embedding import create_vector_db
from rag import ask_question


def build_index():
    print("Loading PDF...")
    documents = load_pdf()

    print(f"Documents loaded: {len(documents)}")

    print("Splitting documents...")
    chunks = split_documents(documents)

    print(f"Chunks created: {len(chunks)}")

    print("Creating vector database...")
    create_vector_db(chunks)

    print("Vector database created successfully.")


def chat():
    print("\nSecure Local RAG Chatbot")
    print("Type 'exit' to stop.\n")

    while True:
        question = input("Ask your question: ")

        if question.lower() in ["exit", "quit"]:
            print("Goodbye.")
            break

        response = ask_question(question)

        print("\nAnswer:")
        print(response["answer"])

        print("\nSources:")
        for source in response["sources"]:
            print(f"- Page: {source['page']}, File: {source['source']}")

        print("\n" + "-" * 60 + "\n")


if __name__ == "__main__":
    chat()