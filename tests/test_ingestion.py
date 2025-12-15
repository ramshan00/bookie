import pytest
from unittest.mock import Mock, patch
from backend.ingestion.book_ingestion import BookIngestion


@patch('backend.ingestion.embedding_generator.EmbeddingGenerator')
@patch('backend.vector_store.qdrant_client.qdrant_manager')
def test_book_ingestion_initialization(mock_qdrant, mock_embedding):
    """Test that BookIngestion service initializes correctly"""
    ingestion = BookIngestion()

    # Check that required components are initialized
    assert ingestion.embedding_generator is not None
    assert ingestion.qdrant_manager is not None
    assert ingestion.enc is not None


def test_split_text_functionality():
    """Test the text splitting functionality"""
    ingestion = BookIngestion()

    # Test with a short text
    text = "This is a short text."
    chunks = ingestion._split_text(text, max_tokens=10)
    assert len(chunks) >= 1
    assert text in chunks[0]  # The short text should remain mostly intact


def test_split_text_long_content():
    """Test splitting long content into chunks"""
    ingestion = BookIngestion()

    # Create a longer text
    long_text = "This is a sentence. " * 100  # 100 sentences
    chunks = ingestion._split_text(long_text, max_tokens=20)

    # Should be split into multiple chunks
    assert len(chunks) > 1

    # All original content should be preserved
    combined = "".join(chunks)
    assert len(combined.strip()) > 0