import os
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

from config import DATA_DIR, CHUNK_SIZE, CHUNK_OVERLAP


def load_all_pdfs():

    documents = []

    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)

    for file_name in os.listdir(DATA_DIR):

        if file_name.lower().endswith(".pdf"):

            file_path = os.path.join(DATA_DIR, file_name)

            loader = PyPDFLoader(file_path)

            docs = loader.load()

            for doc in docs:
                doc.metadata["source_type"] = "pdf"
                doc.metadata["file_name"] = file_name
                doc.metadata["source_id"] = file_path

            documents.extend(docs)

    return documents


def split_documents(documents):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP
    )

    return splitter.split_documents(documents)