class ChatRequest(BaseModel):

    message: str

    chat_id: int | None = None