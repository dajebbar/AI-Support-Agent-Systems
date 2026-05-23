# Dashboard Backend

from fastapi import FastAPI
from datetime import datetime
import json

app = FastAPI()

# In-memory storage for demo (would use database in production)
logs = []

@app.get('/metrics')
async def get_metrics():
    """Get key performance metrics"""
    metrics = {
        'response_times': {
            'web': 12.5,
            'email': 45.2,
            'whatsapp': 28.7
        },
        'messages_handled': 1245,
        'escalations': 23,
        'csat': 4.8,
        'timestamp': datetime.now().isoformat()
    }
    return metrics

@app.get('/logs')
async def get_logs(limit: int = 100):
    """Get recent logs"""
    return logs[-limit:]

@app.post('/logs')
async def add_log(log_entry: dict):
    """Add a log entry"""
    log_entry['timestamp'] = datetime.now().isoformat()
    logs.append(log_entry)
    return {'status': 'logged'}

# Dashboard frontend would be served separately