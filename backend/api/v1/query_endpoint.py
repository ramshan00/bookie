from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import Optional
import uuid
from backend.database.connection import get_db
from backend.services.rag_service import RAGService
from pydantic import BaseModel, Field


class QueryRequest(BaseModel):
    question: str = Field(..., description="The user's question about the book content", example="What are the key principles of the framework discussed in chapter 3?")
    selected_text: Optional[str] = Field(None, description="Optional text selected by the user on the current page", example="The framework consists of three main principles: simplicity, maintainability, and scalability.")
    session_id: Optional[str] = Field(None, description="Optional session identifier to maintain conversation context", example="a1b2c3d4-e5f6-7890-1234-567890abcdef")


class SourceReference(BaseModel):
    title: str = Field(..., description="Title of the source document", example="Chapter 3: Framework Principles")
    url: str = Field(..., description="URL to the source document", example="/docs/chapter3")
    relevance_score: float = Field(..., description="Relevance score of the source to the query", ge=0, le=1, example=0.85)


class ResponseMetadata(BaseModel):
    processing_time: Optional[int] = Field(None, description="Time taken to process the query in milliseconds", example=1250)
    tokens_used: Optional[int] = Field(None, description="Number of tokens used in the response", example=45)


class QueryResponse(BaseModel):
    answer: str = Field(..., description="The generated answer to the user's question", example="The framework discussed in chapter 3 has three key principles: simplicity, maintainability, and scalability. These principles help ensure that the system remains easy to understand, modify, and extend over time.")
    session_id: str = Field(..., description="The session identifier, either provided or newly created", example="a1b2c3d4-e5f6-7890-1234-567890abcdef")
    source_references: Optional[list[SourceReference]] = Field(None, description="Optional references to source documents used in the response")
    metadata: Optional[ResponseMetadata] = Field(None, description="Optional response metadata")


router = APIRouter()


@router.post("/query", response_model=QueryResponse)
async def query_endpoint(
    request: QueryRequest,
    db: Session = Depends(get_db)
):
    """
    Process a user query against the book content
    Accepts a user question and optional selected text, returns a relevant answer based on book content
    """
    try:
        # Initialize RAG service
        rag_service = RAGService()

        # Get or create session
        session = rag_service.get_or_create_session(db, request.session_id)

        # Save user message
        rag_service.save_message(
            db=db,
            session_id=session.id,
            role="user",
            content=request.question
        )

        # Perform RAG query
        result = rag_service.query_rag(
            question=request.question,
            selected_text=request.selected_text
        )

        # Save assistant message
        assistant_message = rag_service.save_message(
            db=db,
            session_id=session.id,
            role="assistant",
            content=result["answer"],
            source_references=result["source_references"]
        )

        # Prepare response
        response = QueryResponse(
            answer=result["answer"],
            session_id=str(session.id),
            source_references=result["source_references"]
        )

        return response

    except Exception as e:
        # Log the error (in production, use proper logging)
        print(f"Error processing query: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error")