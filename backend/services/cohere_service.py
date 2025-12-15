import cohere
from typing import List, Dict, Any
from backend.config.settings import settings


class CohereService:
    def __init__(self):
        self.client = cohere.Client(settings.COHERE_API_KEY)

    def generate_response(self, question: str, context: List[Dict[str, Any]], selected_text: str = None) -> str:
        """
        Generate a response based on the question and retrieved context using Cohere

        Args:
            question: The user's question
            context: List of relevant documents retrieved from vector store
            selected_text: Optional selected text for focused queries

        Returns:
            Generated response
        """
        # Build the context string from retrieved documents
        context_docs = []
        for doc in context:
            context_docs.append({"title": doc.get("metadata", {}).get("title", "Document"), "snippet": doc["text"]})

        # Cohere RAG uses 'documents' parameter for grounded generation
        # or we can construct a prompt similarly to OpenAI if we want standard generation
        
        # Method 1: Prompt Construction (Closer to original implementation)
        context_str = ""
        for i, doc in enumerate(context):
            context_str += f"Document {i+1}: {doc['text']}\n\n"

        if selected_text:
            prompt = f"""The user has selected the following text and has a question about it:

Selected Text: {selected_text}

Question: {question}

Based on the following additional context, please answer the user's question:
{context_str}

Answer:"""
        else:
            prompt = f"""Please answer the user's question based on the following context:

Question: {question}

Context:
{context_str}

Answer:"""

        # Call Cohere API
        response = self.client.chat(
            model=settings.COHERE_MODEL,
            message=prompt,
            temperature=0.7,
            # We could pass documents=context_docs here for citation generation, 
            # but to match exact behavior of previous service, we'll succinct prompt injection first.
            # However, Cohere recommends passing documents. Let's stick to prompt for drop-in replacement consistency.
        )

        return response.text
