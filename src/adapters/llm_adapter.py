"""
Amazon Bedrock adapter for AI model interactions.
"""
import boto3
import json

# Initialize Bedrock client outside handler for reuse
bedrock_runtime = boto3.client('bedrock-runtime')


def get_ai_response(prompt: str) -> str:
    """Get AI response from Amazon Bedrock."""
    model_id = "anthropic.claude-3-haiku-20240307-v1:0"
    
    body = json.dumps({
        "anthropic_version": "bedrock-2023-05-31",
        "max_tokens": 1000,
        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ]
    })
    
    response = bedrock_runtime.invoke_model(
        modelId=model_id,
        body=body,
        contentType='application/json'
    )
    
    response_body = json.loads(response['body'].read())
    return response_body['content'][0]['text']