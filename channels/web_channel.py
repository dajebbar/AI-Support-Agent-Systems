# Web Channel Handler

from fastapi import Request
from core.agent import process_message

@app.post('/webhook')
async def webhook_endpoint(request: Request):
    data = await request.json()

    # Extract message from web event
    message = {
        'text': data.get('user_message', '') or data.get('message', ''),
        'channel': 'web',
        'customer_id': data.get('customer_id', 'anon')
    }

    # Process through core agent
    await process_message(message)

# Web interface endpoints would go here (React components, etc.)