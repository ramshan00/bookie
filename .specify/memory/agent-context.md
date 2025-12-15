# Agent Context for RAG Chatbot Implementation

## Technologies Used

### Frontend
- React: Component-based UI library
- TypeScript: Type-safe JavaScript
- Docusaurus: Static site generator for documentation

### Backend
- FastAPI: Modern Python web framework
- OpenAI API: Language model for response generation
- Qdrant: Vector database for document retrieval
- PostgreSQL: Relational database for session storage

### Architecture Patterns
- REST API: Communication between frontend and backend
- RAG (Retrieval-Augmented Generation): Architecture pattern for question-answering
- Component Embedding: React components embedded in MDX pages

## Key Implementation Details

### Chat Interface Components
- MessageBubble: Displays user vs bot messages
- MessageInput: Input field with send functionality
- LoadingIndicator: Shows processing state
- TextSelectionHandler: Captures selected text for context

### API Contract
- POST /api/query: Process user questions and return answers
- Request: { question: string, selected_text?: string, session_id?: string }
- Response: { answer: string, session_id: string, source_references?: array }

### Data Model
- ChatSession: Represents a conversation session
- ChatMessage: Individual messages within a session

### Integration Points
- Docusaurus MDX pages: Where chatbot is embedded
- Qdrant vector store: For document retrieval
- Neon Postgres: For session and message persistence
