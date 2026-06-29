Project Overview:
    This project demonstrates setting up a local AI development environment using:

    - LangChain
    - OpenRouter/OpenAI-compatible API
    - LangSmith
    - Python

Architecture:
    User Question
        ↓
    Prompt Template
        ↓
    LangChain Chain
        ↓
    LLM
        ↓
    Response

        +
    LangSmith Tracing

Installation:
    pip install -r requirements.txt
    Environment Variables
    OPENAI_API_KEY=...
    LANGCHAIN_API_KEY=...
    LANGCHAIN_TRACING_V2=true
    LANGCHAIN_PROJECT=ai-dev-environment

Run:
    python app.py