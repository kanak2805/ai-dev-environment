import os
import time

from dotenv import load_dotenv

from langsmith import traceable

from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from app.services.rag.rag_chat import (
    rag_answer
)

load_dotenv()

# =====================================================
# LLM
# =====================================================

llm = ChatOpenAI(
    model="openai/gpt-4o-mini",
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
    temperature=0.3,
    max_tokens=1500
)

# =====================================================
# PROMPT
# =====================================================

prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
You are a Senior AI Engineer and Technical Mentor.

Always respond in MARKDOWN.

Use the following structure:

# Topic

## Definition

Explain simply.

## How It Works

Step-by-step explanation.

## Example

Give a practical example.

## Interview Perspective

Mention what interviewers expect.

## Key Takeaways

- Point 1
- Point 2
- Point 3

Rules:
- Never return a wall of text.
- Use headings.
- Use bullet points.
- Use tables whenever useful.
- Format code using markdown code blocks.
"""
        ),
        (
            "placeholder",
            "{chat_history}"
        ),
        (
            "human",
            "{question}"
        )
    ]
)

chain = prompt | llm

# =====================================================
# RESPONSE FUNCTION
# =====================================================

@traceable(name="chat_response")
def get_response(
    question,
    chat_history=None
):

    try:

        start_time = time.time()

        # ----------------------------------
        # Try RAG First
        # ----------------------------------

        rag_result = rag_answer(
            question
        )

        rag_answer_text = rag_result.get(
            "answer",
            ""
        )

        citations = rag_result.get(
            "citations",
            []
        )

        # ----------------------------------
        # If RAG found answer
        # ----------------------------------

        if (
            rag_answer_text
            and
            "could not find"
            not in rag_answer_text.lower()
        ):

            return (

                rag_answer_text +

                "\n\n### Sources\n" +

                "\n".join(
                    [
                        f"- {c}"
                        for c in citations
                    ]
                ),

                {
                    "response_time": round(
                        time.time() - start_time,
                        2
                    ),
                    "model_name": "RAG"
                }
            )

        # ----------------------------------
        # Fallback to GPT
        # ----------------------------------

        response = chain.invoke(
            {
                "question": question,
                "chat_history":
                chat_history or []
            }
        )

        metadata = (
            response.response_metadata
        )

        usage = metadata.get(
            "token_usage",
            {}
        )

        return (

            response.content,

            {

                "response_time": round(
                    time.time() - start_time,
                    2
                ),

                "prompt_tokens":
                usage.get(
                    "prompt_tokens",
                    0
                ),

                "completion_tokens":
                usage.get(
                    "completion_tokens",
                    0
                ),

                "total_tokens":
                usage.get(
                    "total_tokens",
                    0
                ),

                "model_name":
                "GPT-4o-mini"
            }
        )

    except Exception as e:

        return (
            str(e),
            {}
        )