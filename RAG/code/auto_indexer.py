import os

from loader import load_all_pdfs, split_documents
from confluence_loader import load_confluence_pages
from embedding import add_documents_to_vector_db


def auto_sync():

    print("Checking PDF files...")

    pdf_docs = load_all_pdfs()

    print(f"PDF documents loaded: {len(pdf_docs)}")

    print("Checking Confluence pages...")

    confluence_docs = load_confluence_pages()

    print(f"Confluence documents loaded: {len(confluence_docs)}")

    all_docs = pdf_docs + confluence_docs

    print(f"Total documents: {len(all_docs)}")

    print("Splitting documents into chunks...")

    chunks = split_documents(all_docs)

    print(f"Chunks created: {len(chunks)}")

    print("Creating embeddings and storing in Chroma DB...")

    add_documents_to_vector_db(chunks)

    print("Sync completed successfully.")

    return {
        "documents": len(all_docs),
        "chunks": len(chunks)
    }