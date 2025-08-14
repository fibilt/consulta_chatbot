# Webhook Integration Setup

## Overview
The AI Chatbot supports both simulation mode and real webhook integration. By default, it runs in simulation mode for testing purposes.

## Webhook Configuration

### 1. Create Secrets File
Copy the example secrets file and configure your webhook:

```bash
cp .streamlit/secrets.toml.example .streamlit/secrets.toml
```

### 2. Configure Your Webhook URL
Edit `.streamlit/secrets.toml` and set your webhook URL:

```toml
[default]
WEBHOOK_URL = "https://your-ai-service.com/api/chat"
WEBHOOK_TOKEN = "your-authentication-token"  # Optional
```

### 3. Webhook Request Format
The application sends POST requests with this JSON structure:

```json
{
  "message": "User's message text",
  "user_id": "streamlit_user", 
  "timestamp": 1234567890.123
}
```

### 4. Expected Response Format
Your webhook should return JSON in one of these formats:

```json
{
  "response": "AI response text"
}
```

or

```json
{
  "message": "AI response text"
}
```

## Common AI Service Examples

### OpenAI API Integration
For OpenAI API integration, you would need a middleware service since OpenAI uses a different request format.

### Custom Webhook Service
Create a simple webhook server that accepts the request format above and returns the expected response format.

## Error Handling
The application handles various error scenarios:
- Connection timeouts (30 seconds)
- Network connection errors
- HTTP status errors
- JSON parsing errors

If any error occurs, the application displays a user-friendly error message and continues functioning.

## Testing
- **Without webhook**: Application runs in simulation mode
- **With webhook**: Set `WEBHOOK_URL` in secrets.toml to enable real integration

## Security Notes
- Never commit `secrets.toml` to version control
- Use HTTPS URLs for production webhooks
- Keep authentication tokens secure
- The `secrets.toml.example` file is safe to commit as it contains no real credentials