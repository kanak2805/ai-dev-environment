class Chat(Base):

    __tablename__ = "chats"

    id = Column(
        Integer,
        primary_key=True
    )

    title = Column(String)


class Message(Base):

    __tablename__ = "messages"

    id = Column(
        Integer,
        primary_key=True
    )

    chat_id = Column(Integer)

    role = Column(String)

    content = Column(String)