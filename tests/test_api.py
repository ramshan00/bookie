import pytest
from fastapi.testclient import TestClient
from backend.main import app


@pytest.fixture
def client():
    return TestClient(app)


def test_read_root(client):
    """Test the root endpoint"""
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "RAG Chatbot API is running"}


def test_query_endpoint_exists(client):
    """Test that the query endpoint exists"""
    # Test with a minimal valid request
    response = client.post(
        "/api/query",
        json={"question": "What is this book about?"}
    )
    # Should return 200 OK or 500 (if dependencies not configured)
    # 500 would indicate the endpoint exists but dependencies are missing
    assert response.status_code in [200, 500]