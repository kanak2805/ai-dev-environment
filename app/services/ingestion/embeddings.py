import chromadb

from chromadb.utils.embedding_functions import (
SentenceTransformerEmbeddingFunction
)

CHROMA_PATH = "vector_store"

embedding_function = (
SentenceTransformerEmbeddingFunction(
model_name="all-MiniLM-L6-v2"
)
)

client = chromadb.PersistentClient(
path=CHROMA_PATH
)

collection = client.get_or_create_collection(
name="enterprise_docs",
embedding_function=embedding_function
)

def store_chunks(chunks):

    ids = []
    documents = []
    metadatas = []

    for index, chunk in enumerate(chunks):

        ids.append(
            f"chunk_{index}"
        )

        documents.append(
            chunk.page_content
        )

        metadatas.append(
            chunk.metadata
        )

    collection.add(
        ids=ids,
        documents=documents,
        metadatas=metadatas
    )

    return len(ids)