from qdrant_client import QdrantClient
from qdrant_client.http import models
from typing import List, Dict, Any, Optional
from backend.config.settings import settings
import uuid


class QdrantManager:
    def __init__(self):
        # Initialize Qdrant client
        if settings.QDRANT_API_KEY:
            self.client = QdrantClient(
                url=settings.QDRANT_URL,
                api_key=settings.QDRANT_API_KEY,
            )
        else:
            self.client = QdrantClient(
                url=settings.QDRANT_URL,
            )

        self.collection_name = settings.COLLECTION_NAME
        self._create_collection_if_not_exists()

    def _create_collection_if_not_exists(self):
        """
        Create the collection if it doesn't exist
        """
        try:
            # Try to get collection info to check if it exists
            self.client.get_collection(self.collection_name)
        except:
            # Collection doesn't exist, create it
            self.client.create_collection(
                collection_name=self.collection_name,
                vectors_config=models.VectorParams(
                    size=1024,  # Default size for Cohere embed-english-v3.0 embeddings
                    distance=models.Distance.COSINE
                )
            )

    def add_embeddings(self, texts: List[str], metadatas: List[Dict[str, Any]] = None) -> List[str]:
        """
        Add text embeddings to the collection

        Args:
            texts: List of texts to embed and store
            metadatas: Optional list of metadata for each text

        Returns:
            List of IDs of the added embeddings
        """
        if metadatas is None:
            metadatas = [{}] * len(texts)

        # Generate unique IDs for the points
        ids = [str(uuid.uuid4()) for _ in texts]

        # In a real implementation, you would generate embeddings here
        # For now, we'll use placeholder vectors (zeros)
        # In practice, you'd use OpenAI's embedding API or similar
        vectors = [[0.0] * 1024 for _ in texts]  # Placeholder vectors

        # Prepare points for insertion
        points = [
            models.PointStruct(
                id=ids[i],
                vector=vectors[i],
                payload={
                    "text": texts[i],
                    "metadata": metadatas[i]
                }
            )
            for i in range(len(texts))
        ]

        # Upload points to the collection
        self.client.upsert(
            collection_name=self.collection_name,
            points=points
        )

        return ids

    def search_similar(self, query_vector: List[float], top_k: int = 5, metadata_filter: Dict[str, Any] = None) -> List[Dict[str, Any]]:
        """
        Search for similar embeddings to the query vector

        Args:
            query_vector: Vector to search for similarity
            top_k: Number of top results to return
            metadata_filter: Optional filter for metadata

        Returns:
            List of similar documents with their metadata
        """
        # Prepare filter if provided
        qdrant_filter = None
        if metadata_filter:
            qdrant_filter = models.Filter(
                must=[
                    models.FieldCondition(
                        key=f"metadata.{key}",
                        match=models.MatchValue(value=value)
                    )
                    for key, value in metadata_filter.items()
                ]
            )

        # Perform search
        search_results = self.client.search(
            collection_name=self.collection_name,
            query_vector=query_vector,
            limit=top_k,
            query_filter=qdrant_filter
        )

        # Extract results
        results = []
        for result in search_results:
            results.append({
                "id": result.id,
                "text": result.payload.get("text", ""),
                "metadata": result.payload.get("metadata", {}),
                "score": result.score
            })

        return results

    def get_document_by_id(self, doc_id: str) -> Optional[Dict[str, Any]]:
        """
        Retrieve a document by its ID

        Args:
            doc_id: ID of the document to retrieve

        Returns:
            Document content and metadata, or None if not found
        """
        points = self.client.retrieve(
            collection_name=self.collection_name,
            ids=[doc_id]
        )

        if not points:
            return None

        point = points[0]
        return {
            "id": point.id,
            "text": point.payload.get("text", ""),
            "metadata": point.payload.get("metadata", {})
        }


# Global instance
qdrant_manager = QdrantManager()