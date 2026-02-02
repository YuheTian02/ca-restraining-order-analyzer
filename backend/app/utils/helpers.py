"""
Utility helper functions
"""

from typing import Any, Dict


def format_error_message(error: Exception) -> str:
    """Format error message for API response"""
    return str(error)


def validate_case_input(data: Dict[str, Any]) -> bool:
    """Validate case input data"""
    required_fields = [
        "harassment_type",
        "num_incidents",
        "incident_descriptions",
        "most_recent_incident_days_ago"
    ]
    
    for field in required_fields:
        if field not in data:
            return False
    
    return True

