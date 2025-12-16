# Use Python 3.11 as the base image
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Install system dependencies and Node.js (for Docusaurus build)
RUN apt-get update && apt-get install -y \
    curl \
    gnupg \
    && curl -fsSL https://deb.nodesource.com/setup_20.x | bash - \
    && apt-get install -y nodejs \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

# Copy frontend dependency files
COPY package.json package-lock.json ./

# Install frontend dependencies
RUN npm ci

# Copy the rest of the application files
COPY . .

# Build the Docusaurus frontend
RUN npm run build

# Install backend dependencies
RUN pip install --no-cache-dir -r backend/requirements.txt

# Create a non-root user (good practice and often required by HF Spaces)
RUN useradd -m -u 1000 user
USER user
ENV HOME=/home/user \
    PATH=/home/user/.local/bin:$PATH

# Expose the port HF Spaces expects
EXPOSE 7860

# Command to run the application
# We use uvicorn directly or via gunicorn. 
# Since we are in /app, and backend code is in /app/backend, we run:
CMD ["gunicorn", "--worker-class", "uvicorn.workers.UvicornWorker", "--bind", "0.0.0.0:7860", "backend.main:app"]
