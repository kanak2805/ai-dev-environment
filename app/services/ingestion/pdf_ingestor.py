from langchain_community.document_loaders import (
    PyPDFLoader
)

from app.services.ingestion.chunker import (
    chunk_documents
)

from app.services.ingestion.embeddings import (
    store_chunks
)


def ingest_pdf(
    file_path
):

    loader = PyPDFLoader(
        file_path
    )

    docs = loader.load()

    chunks = chunk_documents(
        docs
    )

    count = store_chunks(
        chunks
    )

    count = ingest_pdf(
        upload_path
    )

    return count