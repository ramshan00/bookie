# Quickstart Guide: RAG Chatbot Development

## Prerequisites

- Node.js 18+ for Docusaurus development
- Python 3.9+ for FastAPI backend
- Docker for Qdrant vector store
- Access to OpenAI API
- Neon Postgres database

## Environment Setup

### Backend Setup
```bash
# Create Python virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install fastapi uvicorn python-dotenv openai qdrant-client psycopg2-binary

# Set environment variables
export OPENAI_API_KEY="your-openai-api-key"
export QDRANT_URL="http://localhost:6333"
export DATABASE_URL="your-neon-postgres-connection-string"
```

### Frontend Setup
```bash
# Navigate to project root
cd /path/to/your/docusaurus/project

# Install dependencies
npm install
```

### Vector Store Setup
```bash
# Start Qdrant using Docker
docker run -p 6333:6333 -p 6334:6334 \
    -v $(pwd)/qdrant_storage:/qdrant/storage:z \
    qdrant/qdrant
```

## Running the Application

### Backend
```bash
# Start the FastAPI server
uvicorn main:app --reload --port 8000
```

### Frontend
```bash
# Start Docusaurus development server
npm run start
```

## Key Components

### Backend Structure
```
backend/
├── main.py              # FastAPI application
├── models/              # Data models
│   ├── database.py      # Database models
│   └── request.py       # Request/response models
├── services/            # Business logic
│   ├── rag_service.py   # RAG processing
│   └── chat_service.py  # Chat session management
├── api/                 # API routes
│   └── v1/              # API version 1 routes
└── config/              # Configuration
    └── settings.py      # Settings and environment variables
```

### Frontend Components
```
src/
└── components/
    └── Chatbot/
        ├── Chatbot.tsx          # Main chatbot component
        ├── MessageBubble.tsx    # Individual message display
        ├── MessageInput.tsx     # Input field and send button
        ├── LoadingIndicator.tsx # Loading state indicator
        └── TextSelectionHandler.tsx # Text selection functionality
```

## API Endpoints

- `POST /api/query` - Process user queries against book content

## Database Schema

The application uses two main tables:

1. `chat_sessions` - Stores conversation sessions
2. `chat_messages` - Stores individual messages within sessions

## Development Workflow

1. Make changes to backend in the `backend/` directory
2. Make changes to frontend components in `src/components/Chatbot/`
3. Update vector embeddings when book content changes
4. Test the integration by starting both servers

## Testing

### Backend Tests
```bash
# Run backend tests
python -m pytest tests/
```

### Frontend Tests
```bash
# Run frontend tests
npm test
```

## Deployment

1. Build the Docusaurus site: `npm run build`
2. Deploy the backend to your preferred hosting platform
3. Configure environment variables for production
4. Update API endpoints in frontend to point to production backend