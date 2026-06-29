import os

from dotenv import load_dotenv

from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

from app.services.retrieval.retriever import (
    search_documents
)

load_dotenv()

llm = ChatOpenAI(
    model="openai/gpt-4o-mini",
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
    temperature=0.2
)

prompt = ChatPromptTemplate.from_template(
"""
You are a helpful enterprise assistant.

Answer ONLY from the provided context.

If answer is not present in context,
say:

"I could not find this information in the uploaded documents."

Context:
{context}

Question:
{question}

Provide citations using source file names.
"""
)


def rag_answer(question: str):

    docs = search_documents(
        question,
        n_results=5
    )

    context = "\n\n".join(
        [
            d["content"]
            for d in docs
        ]
    )

    response = llm.invoke(
        prompt.format(
            context=context,
            question=question
        )
    )

    citations = list(
        set(
            [
                d["metadata"].get(
                    "source_file",
                    "Unknown"
                )
                for d in docs
            ]
        )
    )

    return {
        "answer": response.content,
        "citations": citations
    }