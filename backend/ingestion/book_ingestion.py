import os
import asyncio
from typing import List, Dict, Any
from pathlib import Path
import markdown
from bs4 import BeautifulSoup
import tiktoken
from backend.ingestion.embedding_generator import EmbeddingGenerator
from backend.vector_store.qdrant_client import qdrant_manager
from backend.config.settings import settings


class BookIngestion:
    def __init__(self):
        self.embedding_generator = EmbeddingGenerator()
        self.qdrant_manager = qdrant_manager
        self.enc = tiktoken.encoding_for_model("gpt-3.5-turbo")

    def _split_text(self, text: str, max_tokens: int = 1000) -> List[str]:
        """
        Split text into chunks of approximately max_tokens length

        Args:
            text: Text to split
            max_tokens: Maximum number of tokens per chunk

        Returns:
            List of text chunks
        """
        # Get the length of the text in tokens
        tokens = self.enc.encode(text)
        chunks = []

        # Split into chunks of max_tokens
        for i in range(0, len(tokens), max_tokens):
            chunk_tokens = tokens[i:i + max_tokens]
            chunk_text = self.enc.decode(chunk_tokens)
            chunks.append(chunk_text)

        return chunks

    def _extract_text_from_mdx(self, file_path: str) -> str:
        """
        Extract text content from an MDX file

        Args:
            file_path: Path to the MDX file

        Returns:
            Extracted text content
        """
        with open(file_path, 'r', encoding='utf-8') as file:
            content = file.read()

        # Remove frontmatter if present (content between --- delimiters)
        if content.startswith('---'):
            parts = content.split('---', 2)
            if len(parts) > 2:
                content = parts[2]

        # Convert markdown to HTML then extract text
        html = markdown.markdown(content)
        soup = BeautifulSoup(html, 'html.parser')
        return soup.get_text(separator=' ', strip=True)

    def _get_book_files(self, source_dir: str) -> List[str]:
        """
        Get all MDX files from the source directory

        Args:
            source_dir: Directory containing book content

        Returns:
            List of MDX file paths
        """
        mdx_files = []
        for root, dirs, files in os.walk(source_dir):
            for file in files:
                if file.lower().endswith('.mdx') or file.lower().endswith('.md'):
                    mdx_files.append(os.path.join(root, file))
        return mdx_files

    def _process_book_content(self, source_dir: str) -> List[Dict[str, Any]]:
        """
        Process all book content and prepare for embedding

        Args:
            source_dir: Directory containing book content

        Returns:
            List of documents ready for embedding with metadata
        """
        documents = []

        # Get all MDX files
        mdx_files = self._get_book_files(source_dir)

        for file_path in mdx_files:
            # Extract text content
            text_content = self._extract_text_from_mdx(file_path)

            # Split content into chunks
            text_chunks = self._split_text(text_content)

            for i, chunk in enumerate(text_chunks):
                # Create metadata for this chunk
                metadata = {
                    "source_file": file_path,
                    "chunk_index": i,
                    "total_chunks": len(text_chunks)
                }

                documents.append({
                    "text": chunk,
                    "metadata": metadata
                })

        return documents

    def ingest_book(self, source_dir: str) -> int:
        """
        Main method to ingest book content into vector store

        Args:
            source_dir: Directory containing book content

        Returns:
            Number of documents ingested
        """
        print(f"Starting book ingestion from: {source_dir}")

        # Process book content
        documents = self._process_book_content(source_dir)

        if not documents:
            print("No documents found to ingest")
            return 0

        print(f"Processed {len(documents)} document chunks")

        # Extract texts for embedding
        texts = [doc["text"] for doc in documents]
        metadatas = [doc["metadata"] for doc in documents]

        # Generate embeddings
        print("Generating embeddings...")
        embeddings = self.embedding_generator.create_embeddings(texts)

        # Add to vector store (in a real implementation, we'd use the actual embeddings)
        # For now, we'll use the Qdrant manager's add_embeddings method which handles the vector storage
        print("Adding embeddings to vector store...")
        doc_ids = self.qdrant_manager.add_embeddings(texts, metadatas)

        print(f"Successfully ingested {len(documents)} document chunks")
        return len(documents)

    async def ingest_book_async(self, source_dir: str) -> int:
        """
        Async version of ingest_book (for future use)
        """
        return self.ingest_book(source_dir)


# Example usage
if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Ingest book content into vector store")
    parser.add_argument("--source-dir", type=str, required=True, help="Directory containing book content")
    args = parser.parse_args()

    ingestion = BookIngestion()
    count = ingestion.ingest_book(args.source_dir)
    print(f"Ingested {count} document chunks")