import cohere
from typing import List
from backend.config.settings import settings


class EmbeddingGenerator:
    def __init__(self):
        self.client = cohere.Client(settings.COHERE_API_KEY)
        self.model = "embed-english-v3.0" # Default, or embed-multilingual-v3.0

    def create_embeddings(self, texts: List[str]) -> List[List[float]]:
        """
        Generate embeddings for a list of texts using Cohere API

        Args:
            texts: List of texts to generate embeddings for

        Returns:
            List of embedding vectors
        """
        embeddings = []
        
        # Cohere batch size limit is typically higher (96), but let's be safe
        batch_size = 90

        for i in range(0, len(texts), batch_size):
            batch = texts[i:i + batch_size]
            
            # input_type is required for v3 models. 'search_document' for invalid indexing
            response = self.client.embed(
                texts=batch,
                model=self.model,
                input_type="search_document"
            )
            
            embeddings.extend(response.embeddings)

        return embeddings

    def create_single_embedding(self, text: str) -> List[float]:
        """
        Generate a single embedding for a text

        Args:
            text: Text to generate embedding for

        Returns:
            Embedding vector
        """
        # input_type 'search_query' for the question/query
        response = self.client.embed(
            texts=[text],
            model=self.model,
            input_type="search_query"
        )

        return response.embeddings[0]