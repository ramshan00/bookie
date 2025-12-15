# Qwen Chat API Route

This API route provides a Next.js endpoint for interacting with the Qwen AI model (specifically qwen2.5-coder) with comprehensive error handling and debugging capabilities.

## Configuration

### Environment Variables

Add these variables to your `.env` file:

```bash
# Qwen Configuration
QWEN_API_KEY="your-qwen-api-key-here"
QWEN_BASE_URL="https://dashscope.aliyuncs.com/compatible-mode/v1"
QWEN_MODEL="qwen2.5-coder"  # Optional, defaults to qwen2.5-coder
```

## API Endpoints

### POST /api/chat
Send a chat message to the Qwen model.

#### Request Body
```json
{
  "messages": [
    {
      "role": "user",
      "content": "Hello, how are you?"
    }
  ],
  "model": "qwen2.5-coder",
  "temperature": 0.7,
  "max_tokens": 1000
}
```

#### Response
```json
{
  "id": "chatcmpl-...",
  "object": "chat.completion",
  "created": 1234567890,
  "model": "qwen2.5-coder",
  "choices": [...],
  "usage": {...},
  "processing_time": 1234
}
```

### GET /api/chat
Health check endpoint that returns API status and environment configuration.

## Error Handling

The API provides detailed error responses with appropriate HTTP status codes:
- 400: Invalid request format
- 401: Authentication error
- 429: Rate limit exceeded
- 502: Network/Connection errors
- 500: Internal server errors

## Debugging

For detailed debugging information, see the [debugging guide](./debugging-guide.md).

## Usage Example

```javascript
// Frontend usage
const response = await fetch('/api/chat', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
  },
  body: JSON.stringify({
    messages: [
      {
        role: 'user',
        content: 'Write a simple JavaScript function to calculate factorial'
      }
    ]
  })
});

const data = await response.json();
console.log(data.choices[0].message.content);
```