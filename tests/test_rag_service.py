import pytest
from unittest.mock import Mock, patch
from backend.services.rag_service import RAGService


def test_rag_service_initialization():
    """Test that RAG service initializes correctly"""
    rag_service = RAGService()

    # Check that required components are initialized
    assert rag_service.qdrant_manager is not None
    assert rag_service.openai_service is not None
    assert rag_service.embedding_generator is not None


@patch('backend.services.rag_service.EmbeddingGenerator')
@patch('backend.services.rag_service.OpenAIService')
@patch('backend.vector_store.qdrant_client.qdrant_manager')
def test_query_rag_method_exists(mock_qdrant, mock_openai, mock_embedding):
    """Test that the query_rag method exists and has correct signature"""
    # Mock the dependencies
    mock_qdrant.search_similar.return_value = []
    mock_openai.generate_response.return_value = "Test response"
    mock_embedding.create_single_embedding.return_value = [0.1] * 1536

    rag_service = RAGService()

    # Test that the method exists and can be called
    result = rag_service.query_rag("test question")

    # Check that the result has expected structure
    assert "answer" in result
    assert "source_references" in result
    assert "retrieved_context" in result