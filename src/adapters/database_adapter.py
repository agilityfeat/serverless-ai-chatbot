"""
DynamoDB adapter for chat history operations.
"""
import boto3
from typing import List, Dict
from boto3.dynamodb.conditions import Key

# Initialize DynamoDB client outside handler for reuse
dynamodb = boto3.resource('dynamodb')


def get_history(table_name: str, user_id: str, limit: int = 10) -> List[Dict]:
    """Retrieve recent conversation history for a user."""
    table = dynamodb.Table(table_name)
    
    response = table.query(
        KeyConditionExpression=Key('userId').eq(user_id),
        ScanIndexForward=False,  # Sort by timestamp descending (newest first)
        Limit=limit
    )
    
    # Return in chronological order (oldest first) for prompt formatting
    return list(reversed(response['Items']))


def save_message(table_name: str, message_entry: Dict) -> None:
    """Save a message entry to the chat history table."""
    table = dynamodb.Table(table_name)
    table.put_item(Item=message_entry)