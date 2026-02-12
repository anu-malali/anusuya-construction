# Anusuya Construction - Backend API

This is the Python Flask backend for handling contact form submissions and sending WhatsApp notifications.

## Setup

1. Install Python dependencies:

```bash
cd backend
pip install -r requirements.txt
```

2. Set up Twilio for WhatsApp (Optional but recommended):
   - Sign up at https://www.twilio.com/
   - Get your Account SID and Auth Token
   - Enable WhatsApp sandbox: https://console.twilio.com/us1/develop/sms/try-it-out/whatsapp-learn
   - Copy `.env.example` to `.env` and add your credentials

3. Run the development server:

```bash
python app.py
```

The API will be available at `http://localhost:5000`

## Deployment

For production deployment on Vercel or similar platforms, the frontend will call this API endpoint.

### Deploy to Railway/Render:

1. Push this backend folder to a separate Git repository
2. Connect to Railway.app or Render.com
3. Set environment variables in the platform dashboard
4. Update the frontend API URL to point to your deployed backend

## API Endpoints

### POST /api/contact

Submit a contact form request.

**Request Body:**

```json
{
  "name": "John Doe",
  "email": "john@example.com",
  "phone": "1234567890",
  "message": "I need a quote for construction"
}
```

**Response:**

```json
{
  "success": true,
  "message": "Thank you! We have received your details and will contact you soon."
}
```

### GET /health

Health check endpoint.

## WhatsApp Notifications

When a form is submitted, an automated WhatsApp message is sent to +91 8050575248 with the customer details.
