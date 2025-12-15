from typing import List, Dict, Any, Optional
from uuid import UUID
from sqlalchemy.orm import Session
from backend.database.models import ChatSession, ChatMessage
from backend.vector_store.qdrant_client import qdrant_manager
from backend.services.cohere_service import CohereService
from backend.ingestion.embedding_generator import EmbeddingGenerator
import uuid


class RAGService:
    def __init__(self):
        self.qdrant_manager = qdrant_manager
        self.cohere_service = CohereService()
        self.embedding_generator = EmbeddingGenerator()

    def create_session(self, db: Session, user_id: Optional[UUID] = None, metadata: Optional[Dict] = None) -> ChatSession:
        """
        Create a new chat session

        Args:
            db: Database session
            user_id: Optional user ID
            metadata: Optional session metadata

        Returns:
            Created ChatSession object
        """
        session = ChatSession(
            user_id=user_id,
            session_metadata=metadata
        )
        db.add(session)
        db.commit()
        db.refresh(session)
        return session

    def get_or_create_session(self, db: Session, session_id: Optional[str], user_id: Optional[UUID] = None) -> ChatSession:
        """
        Get an existing session or create a new one

        Args:
            db: Database session
            session_id: Optional session ID
            user_id: Optional user ID

        Returns:
            ChatSession object
        """
        if session_id:
            # Try to get existing session
            session_uuid = UUID(session_id)
            session = db.query(ChatSession).filter(ChatSession.id == session_uuid).first()
            if session:
                return session

        # Create new session
        return self.create_session(db, user_id)

    def save_message(self, db: Session, session_id: UUID, role: str, content: str,
                     source_references: Optional[List[Dict[str, Any]]] = None,
                     metadata: Optional[Dict[str, Any]] = None) -> ChatMessage:
        """
        Save a message to the database

        Args:
            db: Database session
            session_id: Session ID
            role: Message role ('user' or 'assistant')
            content: Message content
            source_references: Optional source references
            metadata: Optional message metadata

        Returns:
            Created ChatMessage object
        """
        message = ChatMessage(
            session_id=session_id,
            role=role,
            content=content,
            source_references=source_references,
            message_metadata=metadata
        )
        db.add(message)
        db.commit()
        db.refresh(message)
        return message

    def get_session_history(self, db: Session, session_id: UUID, limit: int = 10) -> List[ChatMessage]:
        """
        Get conversation history for a session

        Args:
            db: Database session
            session_id: Session ID
            limit: Maximum number of messages to return

        Returns:
            List of ChatMessage objects
        """
        messages = db.query(ChatMessage)\
            .filter(ChatMessage.session_id == session_id)\
            .order_by(ChatMessage.timestamp.desc())\
            .limit(limit)\
            .all()
        # Reverse to get chronological order
        return list(reversed(messages))

    def query_rag(self, question: str, selected_text: Optional[str] = None, top_k: int = 5) -> Dict[str, Any]:
        """
        Perform RAG query to answer a question

        Args:
            question: The user's question
            selected_text: Optional selected text for focused queries
            top_k: Number of top results to retrieve

        Returns:
            Dictionary with answer and source references
        """
        # Generate embedding for the question
        query_embedding = self.embedding_generator.create_single_embedding(question)

        # Search in vector store
        # If selected_text is provided, we could potentially use it to refine the search
        # For now, we'll search in the general collection
        search_results = self.qdrant_manager.search_similar(
            query_vector=query_embedding,
            top_k=top_k
        )

        # Generate response using Cohere
        answer = self.cohere_service.generate_response(
            question=question,
            context=search_results,
            selected_text=selected_text
        )

        # Prepare source references
        source_references = []
        for result in search_results:
            source_references.append({
                "title": result.get("metadata", {}).get("source_file", "Unknown"),
                "url": result.get("metadata", {}).get("source_file", ""),
                "relevance_score": result.get("score", 0.0)
            })

        return {
            "answer": answer,
            "source_references": source_references,
            "retrieved_context": search_results
        }