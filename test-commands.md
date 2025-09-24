# Test Commands

## curl Examples

Replace `YOUR_API_ENDPOINT` with your actual API Gateway URL from the deployment output.

### Basic Chat Test
```bash
curl -X POST YOUR_API_ENDPOINT/chat \
  -H "Content-Type: application/json" \
  -d '{"userId": "test-user-1", "message": "Hello, introduce yourself!"}'
```

### Conversation History Test
```bash
# First message
curl -X POST YOUR_API_ENDPOINT/chat \
  -H "Content-Type: application/json" \
  -d '{"userId": "conversation-test", "message": "My name is John"}'

# Second message (should reference history)
curl -X POST YOUR_API_ENDPOINT/chat \
  -H "Content-Type: application/json" \
  -d '{"userId": "conversation-test", "message": "What is my name?"}'
```

### Error Testing
```bash
# Missing userId
curl -X POST YOUR_API_ENDPOINT/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Hello"}'

# Missing message
curl -X POST YOUR_API_ENDPOINT/chat \
  -H "Content-Type: application/json" \
  -d '{"userId": "test"}'
```

## Postman Collection JSON

```json
{
  "info": {
    "name": "Serverless AI Chatbot",
    "schema": "https://schema.getpostman.com/json/collection/v2.1.0/collection.json"
  },
  "item": [
    {
      "name": "Chat Request",
      "request": {
        "method": "POST",
        "header": [
          {
            "key": "Content-Type",
            "value": "application/json"
          }
        ],
        "body": {
          "mode": "raw",
          "raw": "{\n  \"userId\": \"test-user\",\n  \"message\": \"Hello, how are you?\"\n}"
        },
        "url": {
          "raw": "{{API_ENDPOINT}}/chat",
          "host": ["{{API_ENDPOINT}}"],
          "path": ["chat"]
        }
      }
    }
  ],
  "variable": [
    {
      "key": "API_ENDPOINT",
      "value": "https://your-api-id.execute-api.region.amazonaws.com/Prod"
    }
  ]
}
```