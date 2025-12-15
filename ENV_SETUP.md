# Environment Setup Guide

This guide explains how to set up the required environment variables for the RAG Chatbot application.

## Backend Environment Variables

Create a `.env` file in the `backend/config/` directory with the following variables:

### Database Configuration (Neon PostgreSQL)
- `DATABASE_URL`: Your Neon PostgreSQL connection string
  - Example: `postgresql://username:password@ep-still-salad-a4cc5yot-pooler.us-east-1.aws.neon.tech/neondb?sslmode=require`
  - Get this from your Neon dashboard

### Qdrant Vector Database Configuration
- `QDRANT_URL`: Your Qdrant Cloud cluster URL
  - Example: `https://your-cluster-id.us-east4-0.gcp.cloud.qdrant.io:6333`
  - Get this from your Qdrant Cloud dashboard
- `QDRANT_API_KEY`: Your Qdrant API key
  - Get this from your Qdrant Cloud dashboard
- `COLLECTION_NAME`: Name of the vector collection (default: `book_embeddings`)

### OpenAI Configuration
- `OPENAI_API_KEY`: Your OpenAI API key
  - Get this from https://platform.openai.com/api-keys
- `OPENAI_MODEL`: Model to use (default: `gpt-4o-mini`)

### Application Configuration
- `PORT`: Port to run the backend server (default: `8000`)

## Frontend Environment Variables

For local development, you can set the following environment variable:

- `REACT_APP_API_BASE_URL`: Base URL for API calls (default: `/api`)
  - For local development: `http://localhost:8000`
  - For production: `/api` (proxy path)

## Setup Instructions

1. Copy the `.env.example` file to `.env`:
   ```bash
   cp .env.example .env
   ```

2. Update the values with your actual credentials

3. For Neon PostgreSQL:
   - Sign up at https://neon.tech/
   - Create a new project
   - Get the connection string from the project dashboard

4. For Qdrant:
   - Sign up at https://qdrant.tech/
   - Create a new cluster
   - Get the URL and API key from the cluster dashboard

5. For OpenAI:
   - Sign up at https://platform.openai.com/
   - Create an API key from the API keys section

## Docker Setup

When using Docker, the environment variables from your `.env` file will be automatically loaded. Make sure to set them before running:

```bash
docker-compose up
```

## Security Note

Never commit your actual `.env` file to version control. The `.env` file is already included in `.gitignore` to prevent accidental commits.