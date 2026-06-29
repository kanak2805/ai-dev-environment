from pathlib import Path

from langchain_community.document_loaders import (
    PyPDFLoader
)


def load_documents(path):

    documents = []

    pdf = Path(path)

    loader = PyPDFLoader(
        str(pdf)
    )

    docs = loader.load()

    for doc in docs:

        doc.metadata[
            "source_file"
        ] = pdf.name

    documents.extend(docs)

    return documents