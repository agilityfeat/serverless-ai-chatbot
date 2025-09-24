"""
Core business logic for chat processing.
Framework-agnostic and contains no AWS-specific imports.
"""
from typing import List, Dict
import time


def format_conversation_prompt(history: List[Dict], new_message: str) -> str:
    """Format conversation history and new message into a prompt for the AI."""
    prompt_parts = ["You are a helpful AI assistant. Here is our conversation history:\n"]
    
    for entry in history:
        role = "Human" if entry['source'] == 'USER' else "Assistant"
        prompt_parts.append(f"{role}: {entry['message']}")
    
    prompt_parts.append(f"Human: {new_message}")
    prompt_parts.append("Assistant:")
    
    return "\n".join(prompt_parts)


def create_message_entry(user_id: str, message: str, source: str) -> Dict:
    """Create a standardized message entry for storage."""
    return {
        'userId': user_id,
        'timestamp': int(time.time() * 1000),  # Unix timestamp in milliseconds
        'message': message,
        'source': source
    }


def validate_chat_request(request_body: Dict) -> tuple[bool, str]:
    """Validate the incoming chat request."""
    if not isinstance(request_body, dict):
        return False, "Request body must be a JSON object"
    
    if 'userId' not in request_body or not request_body['userId']:
        return False, "Invalid request body. 'userId' and 'message' are required."
    
    if 'message' not in request_body or not request_body['message']:
        return False, "Invalid request body. 'userId' and 'message' are required."
    
    return True, ""