from sqlalchemy import Column, Integer, String, DateTime, Text, ForeignKey, JSON
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import uuid
from .connection import Base


class ChatSession(Base):
    __tablename__ = "chat_sessions"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False)
    user_id = Column(UUID(as_uuid=True), nullable=True)  # Optional reference to authenticated user
    session_metadata = Column(JSON, nullable=True)  # Additional session metadata (theme, preferences, etc.)

    # Relationship to chat messages
    messages = relationship("ChatMessage", back_populates="session", cascade="all, delete-orphan")


class ChatMessage(Base):
    __tablename__ = "chat_messages"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    session_id = Column(UUID(as_uuid=True), ForeignKey("chat_sessions.id", ondelete="CASCADE"), nullable=False)
    role = Column(String, nullable=False)  # 'user' or 'assistant'
    content = Column(Text, nullable=False)
    timestamp = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    source_references = Column(JSON, nullable=True)  # References to source documents used
    message_metadata = Column(JSON, nullable=True)  # Additional message metadata

    # Relationship to chat session
    session = relationship("ChatSession", back_populates="messages")

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        # Validate role
        if self.role not in ["user", "assistant"]:
            raise ValueError("Role must be either 'user' or 'assistant'")