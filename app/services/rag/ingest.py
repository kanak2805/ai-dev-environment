from app.services.ingestion.loader import (
    load_documents
)

from app.services.ingestion.chunker import (
    chunk_documents
)

from app.services.ingestion.embeddings import (
    store_chunks
)

print("Loading documents...")

documents = load_documents(
    "data/raw_docs"
)

print(
    f"Loaded {len(documents)} pages"
)

print("Chunking documents...")

chunks = chunk_documents(
    documents
)

print(
    f"Generated {len(chunks)} chunks"
)

count = store_chunks(chunks)

print(
    f"Stored {count} chunks in Chroma"
)
