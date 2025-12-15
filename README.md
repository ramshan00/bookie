# Physical AI & Humanoid Robotics - Website

This website is built using [Docusaurus](https://docusaurus.io/), a modern static website generator. It includes a RAG (Retrieval-Augmented Generation) chatbot for interacting with the textbook content.

## Installation

```bash
yarn
```

## Environment Setup

Before running the application, you need to set up the required environment variables:

1. Copy the example environment file:
```bash
cp .env.example .env
```

2. Update the `.env` file with your actual credentials for:
   - Neon PostgreSQL database URL
   - Qdrant vector database URL and API key
   - OpenAI API key

For detailed setup instructions, see [ENV_SETUP.md](./ENV_SETUP.md).

## Local Development

```bash
yarn start
```

This command starts a local development server and opens up a browser window. Most changes are reflected live without having to restart the server.

To run the backend server separately (for API development):
```bash
yarn backend-dev
```

## Build

```bash
yarn build
```

This command generates static content into the `build` directory and can be served using any static contents hosting service.

## Deployment

Using SSH:

```bash
USE_SSH=true yarn deploy
```

Not using SSH:

```bash
GIT_USER=<Your GitHub username> yarn deploy
```

If you are using GitHub pages for hosting, this command is a convenient way to build the website and push to the `gh-pages` branch.
