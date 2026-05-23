# Policy Engine for SLA and Escalation

from datetime import datetime
from core.agent import initiate_handover

class SLAConfig:
    RESPONSE_TIME_THRESHOLD = {
        'web': 30,  # seconds
        'email': 120,
        'whatsapp': 60
    }

    ESCALATION_RULES = {
        'high_priority': 'immediate',
        'low_priority': 'after_24h'
    }

def should_escalate(channel: str, response_time: float) -> bool:
    """Check if response time violates SLA and requires escalation"""
    threshold = SLAConfig.RESPONSE_TIME_THRESHOLD.get(channel, 60)
    return response_time > threshold

def initiate_handover(customer_id: str):
    """Trigger human agent handover with context"""
    # Implementation would connect to CRM or notification system
    print(f"Escalating customer {customer_id} to human agent")

# Placeholder for priority determination logic