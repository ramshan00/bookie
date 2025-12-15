# Debugging Qwen Chat API Network Errors

## Common Network Issues and Solutions

### 1. Connection Timeout Issues
- **Symptoms**: Request takes too long and eventually fails
- **Solutions**:
  - Increase timeout in your request: `timeout: 60000` (60 seconds)
  - Check your internet connection stability
  - Verify the Qwen API endpoint is accessible
  - Try using a different network if possible

### 2. DNS Resolution Errors
- **Symptoms**: Cannot resolve the API endpoint hostname
- **Solutions**:
  - Check your `QWEN_BASE_URL` environment variable
  - Verify the URL format: `https://dashscope.aliyuncs.com/compatible-mode/v1`
  - Test DNS resolution with: `nslookup dashscope.aliyuncs.com`
  - Try using IP address instead of hostname if DNS is problematic

### 3. Firewall/Proxy Issues
- **Symptoms**: Connection refused or blocked
- **Solutions**:
  - Check if your network firewall blocks outbound HTTPS requests
  - Configure proxy settings if behind corporate firewall:
    ```bash
    export HTTPS_PROXY=http://proxy-server:port
    export HTTP_PROXY=http://proxy-server:port
    ```
  - Verify proxy allows connections to the Qwen endpoint

## Environment Configuration

### Required Environment Variables
```bash
# Add these to your .env file
QWEN_API_KEY=your_actual_api_key_here
QWEN_BASE_URL=https://dashscope.aliyuncs.com/compatible-mode/v1
QWEN_MODEL=qwen2.5-coder  # Optional, defaults to qwen2.5-coder
```

### Verification Steps
1. Check environment variables are loaded:
   ```bash
   echo $QWEN_API_KEY
   echo $QWEN_BASE_URL
   ```

2. Test API endpoint accessibility:
   ```bash
   curl -v https://dashscope.aliyuncs.com/compatible-mode/v1/models \
     -H "Authorization: Bearer $QWEN_API_KEY"
   ```

## Debugging Commands

### Test API Endpoint Directly
```bash
# Test with curl
curl -X POST https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $QWEN_API_KEY" \
  -d '{
    "model": "qwen2.5-coder",
    "messages": [
      {
        "role": "user",
        "content": "Hello, world!"
      }
      ],
    "temperature": 0.7
  }'
```

### Check Network Connectivity
```bash
# Test basic connectivity
ping dashscope.aliyuncs.com

# Test HTTPS connectivity
openssl s_client -connect dashscope.aliyuncs.com:443
```

## Common HTTP Status Codes and Solutions

- **401 (Unauthorized)**: Check your `QWEN_API_KEY` environment variable
- **429 (Rate Limited)**: Implement rate limiting or wait before retrying
- **404 (Not Found)**: Verify the model name is correct
- **502/503 (Gateway Errors)**: Check network connectivity or try again later
- **500 (Internal Server Error)**: Contact Qwen support or try again later

## Logging for Debugging

The API route includes comprehensive logging. Check server logs for:
- Environment validation errors
- Request and response details
- Network error information
- Processing time metrics

Example log locations:
- Development: Console output when running `npm run dev`
- Production: Server logs based on your deployment setup

## Troubleshooting Checklist

- [ ] QWEN_API_KEY is set and valid
- [ ] QWEN_BASE_URL is correctly formatted
- [ ] Network allows HTTPS requests to dashscope.aliyuncs.com
- [ ] No firewall/proxy blocking the connection
- [ ] Correct model name specified (qwen2.5-coder)
- [ ] Sufficient rate limit quota available
- [ ] Proper message format in request body

## Testing the API Route

### Using curl
```bash
curl -X POST http://localhost:3000/api/chat \
  -H "Content-Type: application/json" \
  -d '{
    "messages": [
      {
        "role": "user",
        "content": "Hello, how are you?"
      }
    ]
  }'
```

### Using JavaScript fetch
```javascript
fetch('/api/chat', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
  },
  body: JSON.stringify({
    messages: [
      {
        role: 'user',
        content: 'Hello, how are you?'
      }
    ]
  })
})
.then(response => response.json())
.then(data => console.log(data))
.catch(error => console.error('Error:', error));
```