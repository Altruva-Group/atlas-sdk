"""
Input validation utilities.
"""

from typing import Optional


def validate_input(user_intent: str) -> bool:
    """
    Validate user input.
    
    Args:
        user_intent: Natural language problem description
        
    Returns:
        True if input is valid
    """
    
    if not isinstance(user_intent, str):
        raise TypeError("user_intent must be a string")
    
    if len(user_intent.strip()) < 10:
        raise ValueError("Problem description must be at least 10 characters")
    
    if len(user_intent) > 5000:
        raise ValueError("Problem description must not exceed 5000 characters")
    
    return True
