# Research Findings: RAG Chatbot Implementation

## Qdrant Setup for Book Content

### Decision
Use Qdrant Cloud or self-hosted Qdrant instance with document chunking strategy.

### Rationale
Qdrant is a high-performance vector database that's well-suited for RAG applications. It supports semantic search which is essential for finding relevant book content based on user queries.

### Implementation Approach
1. Chunk book content into manageable segments (e.g., paragraphs or sections)
2. Generate embeddings for each chunk using an appropriate model (e.g., OpenAI's text-embedding-ada-002)
3. Store chunks in Qdrant with metadata about their source location
4. Implement a pipeline to update embeddings when book content changes

### Alternatives Considered
- Pinecone: Commercial alternative but with potential cost implications
- Weaviate: Open source alternative with similar capabilities
- Elasticsearch: Good for keyword search but less optimal for semantic search

## Document Embedding Process

### Decision
Use OpenAI's text-embedding-ada-002 model for generating document embeddings.

### Rationale
The OpenAI embedding model provides high-quality semantic representations that work well with the same provider's language models for response generation, ensuring consistency in the RAG pipeline.

### Implementation Approach
1. Parse book content from MDX files into text segments
2. Split content into chunks of appropriate size (1000-2000 tokens)
3. Generate embeddings for each chunk using OpenAI API
4. Store embeddings in Qdrant with metadata
5. Create a scheduled process to refresh embeddings when content changes

### Alternatives Considered
- Sentence Transformers: Open source but may require more tuning
- Cohere embeddings: Alternative commercial option
- Custom embeddings: Higher complexity with uncertain benefits

## Session Management Strategy

### Decision
Implement session management using Neon Postgres with temporary session IDs for anonymous users.

### Rationale
Neon Postgres provides the required persistence for chat logs while allowing us to maintain conversation context. For anonymous users, temporary session IDs will be generated and stored client-side, while authenticated users could have sessions linked to their accounts in the future.

### Implementation Approach
1. Create ChatSession and ChatMessage tables in Neon Postgres
2. Generate session ID on first interaction (stored in browser local storage)
3. Store conversation history in database for context
4. Implement conversation context retrieval for multi-turn conversations
5. Add session cleanup for old/unused sessions

### Alternatives Considered
- In-memory storage: Simpler but loses context on page refresh
- Browser storage only: Limits persistence and analytics capabilities
- Redis: Faster but adds infrastructure complexity

## Additional Research: Text Selection API

### Decision
Use the browser's Selection API combined with a custom React hook for text selection handling.

### Rationale
The native Selection API provides reliable access to user-selected text across different browsers and allows us to capture the selected content to provide context to the RAG system.

### Implementation Approach
1. Create a custom React hook to detect and capture text selection
2. Add event listeners for selection changes
3. Integrate with the chat interface to provide "Ask about selected text" functionality
4. Ensure accessibility compliance for keyboard-only users

## Additional Research: React Chat Components

### Decision
Build custom React components following accessibility best practices rather than using heavy chat libraries.

### Rationale
Custom components will be lighter weight, more easily customizable to match the black-gold theme, and better integrated with the Docusaurus site.

### Implementation Approach
1. Create MessageBubble component for displaying user and bot messages
2. Create MessageInput component with input field and send button
3. Create LoadingIndicator component for response states
4. Ensure all components follow WCAG 2.1 AA accessibility standards
5. Implement keyboard navigation and screen reader support