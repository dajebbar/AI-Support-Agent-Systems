# Email Channel Handler

from fastapi import Request
from core.agent import process_message

@app.post('/email-webhook')
async def email_webhook(request: Request):
    data = await request.json()

    # Extract email content (structure depends on email service)
    message = {
        'text': data.get('body', '') or data.get('text', ''),
        'channel': 'email',
        'customer_id': data.get('from', 'unknown')
    }

    # Process through core agent
    await process_message(message)

# Additional email sending capabilities would go here