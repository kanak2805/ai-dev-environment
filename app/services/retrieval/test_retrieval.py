# app/services/retrieval/test_retrieval.py

from app.services.retrieval.retriever import (
    retrieve_documents
)

results = retrieve_documents(
    "What is Product X?"
)

for index, doc in enumerate(results):

    print("\n")
    print("=" * 50)

    print(
        f"Result {index + 1}"
    )

    print(
        doc["content"][:500]
    )

    print(
        doc["metadata"]
    )