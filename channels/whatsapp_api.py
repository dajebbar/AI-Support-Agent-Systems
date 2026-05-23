# WhatsApp Channel Handler (Twilio example)

from fastapi import Request
from core.agent import process_message

@app.post('/whatsapp-webhook')
async def whatsapp_webhook(request: Request):
    data = await request.json()

    # Extract WhatsApp message (Twilio format example)
    message = {
        'text': data.get('Body', '') or data.get('message', ''),
        'channel': 'whatsapp',
        'customer_id': data.get('From', 'unknown')
    }

    # Process through core agent
    await process_message(message)

# WhatsApp message sending capabilities would go here