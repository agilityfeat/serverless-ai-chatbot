"""
Main Lambda handler for the chat API.
Orchestrates the flow between core logic and adapters.
"""
import json
import os
from core.chat_service import format_conversation_prompt, create_message_entry, validate_chat_request
from adapters.database_adapter import get_history, save_message
from adapters.llm_adapter import get_ai_response

# Environment variables
CHAT_HISTORY_TABLE = os.environ['CHAT_HISTORY_TABLE']


def lambda_handler(event, context):
    """Main Lambda handler function."""
    
    # CORS headers
    cors_headers = {
        'Content-Type': 'application/json',
        'Access-Control-Allow-Origin': '*',
        'Access-Control-Allow-Headers': 'Content-Type',
        'Access-Control-Allow-Methods': 'POST, OPTIONS'
    }
    
    # Handle preflight OPTIONS request
    if event['httpMethod'] == 'OPTIONS':
        return {
            'statusCode': 200,
            'headers': cors_headers,
            'body': ''
        }
    
    try:
        # Parse request body
        body = json.loads(event['body'])
        
        # Validate request
        is_valid, error_message = validate_chat_request(body)
        if not is_valid:
            return {
                'statusCode': 400,
                'headers': cors_headers,
                'body': json.dumps({'error': error_message})
            }
        
        user_id = body['userId']
        user_message = body['message']
        
        # Get conversation history
        history = get_history(CHAT_HISTORY_TABLE, user_id)
        
        # Format prompt with history
        prompt = format_conversation_prompt(history, user_message)
        
        # Get AI response
        ai_response = get_ai_response(prompt)
        
        # Save user message
        user_entry = create_message_entry(user_id, user_message, 'USER')
        save_message(CHAT_HISTORY_TABLE, user_entry)
        
        # Save AI response
        ai_entry = create_message_entry(user_id, ai_response, 'AI')
        save_message(CHAT_HISTORY_TABLE, ai_entry)
        
        # Return response
        return {
            'statusCode': 200,
            'headers': cors_headers,
            'body': json.dumps({'aiResponse': ai_response})
        }
        
    except Exception as e:
        print(f"Error: {str(e)}")
        return {
            'statusCode': 500,
            'headers': cors_headers,
            'body': json.dumps({'error': 'An internal error occurred.'})
        }