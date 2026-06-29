from app.services.ingestion.loader import (
    load_documents
)

from app.services.ingestion.chunker import (
    chunk_documents
)

from app.services.vectorstore.chroma_store import (
    store_chunks
)


def process_document(path):

    docs = load_documents(path)

    chunks = chunk_documents(
        docs
    )

    count = store_chunks(
        chunks
    )

    return count