from app.services.ingestion.embeddings import (
    collection
)

def search_documents(
    query,
    n_results=5
):

    results = collection.query(
        query_texts=[query],
        n_results=n_results
    )

    documents = results["documents"][0]
    metadatas = results["metadatas"][0]

    final_results = []

    for doc, meta in zip(
        documents,
        metadatas
    ):

        final_results.append(
            {
                "content": doc,
                "metadata": meta
            }
        )

    return final_results