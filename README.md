---
title: Physical AI Bookiee Backend
emoji: 📚
colorFrom: blue
colorTo: indigo
sdk: docker
app_port: 7860
pinned: false
---

# Physical AI & Humanoid Robotics - Website

# Physical AI & Humanoid Robotics - Backend API

This is the backend API for the Physical AI & Humanoid Robotics chatbot, designed to be deployed on Hugging Face Spaces.

## Deployment

This application is configured for deployment on **Hugging Face Spaces** using Docker.

- **SDK**: Docker
- **Port**: 7860
- **Framework**: FastAPI

## Local Development

To run the backend locally:

1. **Setup Environment**:
   ```bash
   cp .env.example .env
   # Edit .env with your keys
   ```

2. **Run Server**:
   ```bash
   pip install -r backend/requirements.txt
   uvicorn backend.main:app --reload --port 8000
   ```

## API Documentation

Once running, you can access the interactive API docs at:
- Local: `http://localhost:8000/docs`
- Spaces: `https://huggingface.co/spaces/<username>/<space-name>/docs`
