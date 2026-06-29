from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from fastapi import UploadFile
from fastapi import File

from app.chatbot import get_response

from app.services.chat_service import (
    create_chat,
    save_message,
    get_all_chats,
    get_chat_messages
)
from app.services.ingestion.loader import (
    load_documents
)

from app.services.ingestion.chunker import (
    chunk_documents
)

from app.services.ingestion.embeddings import (
    store_chunks
)

from langchain_core.messages import (
    HumanMessage,
    AIMessage
)

router = APIRouter(
    tags=["AI Assistant"]
)


# =====================================================
# REQUEST MODEL
# =====================================================

from typing import Optional

class ChatRequest(BaseModel):

    message: str = Field(
        min_length=1,
        max_length=5000
    )

    chat_id: Optional[int] = None


# =====================================================
# CHAT API
# =====================================================

@router.post("/chat")
async def chat(request: ChatRequest):

    try:

        chat_id = request.chat_id

        # Create new chat if none exists
        if not chat_id:

            title = (
    request.message[:50]
    if len(request.message) > 50
    else request.message
)

            chat_id = create_chat(
                title
            )

        # Load previous messages
        messages = get_chat_messages(
            chat_id
        )

        chat_history = []

        for msg in messages:

            if msg["role"] == "user":

                chat_history.append(
                    HumanMessage(
                        content=msg["content"]
                    )
                )

            elif msg["role"] == "assistant":

                chat_history.append(
                    AIMessage(
                        content=msg["content"]
                    )
                )

        # Generate AI response
        answer, metadata = get_response(
            request.message,
            chat_history
        )

        # Save user message
        save_message(
            chat_id,
            "user",
            request.message
        )

        # Save AI response
        save_message(
            chat_id,
            "assistant",
            answer
        )

        return {

            "success": True,

            "chat_id": chat_id,

            "answer": answer,

            "metadata": metadata
        }

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=f"Error generating response: {str(e)}"
        )


# =====================================================
# GET ALL CHATS
# =====================================================

@router.get("/chats")
async def chats():

    try:

        return get_all_chats()

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )


# =====================================================
# GET CHAT MESSAGES
# =====================================================

@router.get("/chats/{chat_id}")
async def chat_messages(chat_id: int):

    try:

        return get_chat_messages(
            chat_id
        )

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )

# =====================================================
# Delete CHAT MESSAGES
# =====================================================   

@router.delete("/chats/{chat_id}")
async def delete_chat(chat_id: int):

    try:

        from app.services.chat_service import (
            delete_chat
        )

        delete_chat(chat_id)

        return {
            "success": True
        }

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )
    
# =====================================================
# Analytics
# =====================================================  
@router.get("/stats")
async def stats():

    chats = get_all_chats()

    return {
        "total_chats": len(chats)
    }

#****************** upload document **********************

@router.post("/upload")
async def upload_pdf(
    file: UploadFile = File(...)
):

    try:

        upload_dir = "data/raw_docs"

        os.makedirs(
            upload_dir,
            exist_ok=True
        )

        file_path = (
            f"{upload_dir}/{file.filename}"
        )

        with open(
            file_path,
            "wb"
        ) as buffer:

            buffer.write(
                await file.read()
            )

        # -------------------------
        # Process Document
        # -------------------------

        documents = load_documents(
            file_path
        )

        chunks = chunk_documents(
            documents
        )

        chunk_count = store_chunks(
            chunks
        )

        return {

            "success": True,

            "filename":
            file.filename,

            "chunks":
            chunk_count

        }

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )