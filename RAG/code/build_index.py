from loader import load_pdf, split_documents
from confluence_loader import load_confluence_pages
from embedding import create_vector_db


def build_index():
    all_documents = []

    print("Loading PDF documents...")
    pdf_documents = load_pdf()
    all_documents.extend(pdf_documents)

    print(f"PDF documents loaded: {len(pdf_documents)}")

    print("Loading Confluence pages...")
    confluence_documents = load_confluence_pages(limit=25)
    all_documents.extend(confluence_documents)

    print(f"Confluence pages loaded: {len(confluence_documents)}")

    print("Splitting documents into chunks...")
    chunks = split_documents(all_documents)

    print(f"Total chunks created: {len(chunks)}")

    print("Creating embeddings and vector database...")
    create_vector_db(chunks)

    print("Vector database created successfully.")


if __name__ == "__main__":
    build_index()