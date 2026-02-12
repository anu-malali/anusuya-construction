from flask import Flask, request, jsonify
from flask_cors import CORS
import requests
import os
from datetime import datetime

app = Flask(__name__)
# Enable CORS for all routes and origins
CORS(app, resources={r"/*": {"origins": "*"}})

# Twilio credentials (you'll need to set these as environment variables)
TWILIO_ACCOUNT_SID = os.getenv('TWILIO_ACCOUNT_SID')
TWILIO_AUTH_TOKEN = os.getenv('TWILIO_AUTH_TOKEN')
TWILIO_WHATSAPP_NUMBER = os.getenv('TWILIO_WHATSAPP_NUMBER', 'whatsapp:+14155238886')
ADMIN_WHATSAPP_NUMBER = 'whatsapp:+918050575248'

@app.route('/api/contact', methods=['POST'])
def contact():
    try:
        data = request.get_json()
        
        # Validate required fields
        name = data.get('name')
        email = data.get('email')
        phone = data.get('phone')
        message = data.get('message')
        
        if not all([name, email, phone, message]):
            return jsonify({'error': 'All fields are required'}), 400
        
        # Format the WhatsApp message
        whatsapp_message = f"""
🏗️ *New Quote Request - Anusuya Construction*

👤 *Name:* {name}
📧 *Email:* {email}
📱 *Phone:* {phone}

💬 *Message:*
{message}

⏰ *Received:* {datetime.now().strftime('%d-%m-%Y %I:%M %p')}
"""
        
        # Send WhatsApp message using Twilio
        if TWILIO_ACCOUNT_SID and TWILIO_AUTH_TOKEN:
            try:
                twilio_url = f'https://api.twilio.com/2010-04-01/Accounts/{TWILIO_ACCOUNT_SID}/Messages.json'
                
                response = requests.post(
                    twilio_url,
                    auth=(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN),
                    data={
                        'From': TWILIO_WHATSAPP_NUMBER,
                        'To': ADMIN_WHATSAPP_NUMBER,
                        'Body': whatsapp_message
                    }
                )
                
                if response.status_code != 201:
                    print(f'Twilio error: {response.text}')
                    # Continue even if WhatsApp fails - we'll still log the submission
                    
            except Exception as e:
                print(f'Error sending WhatsApp: {str(e)}')
                # Continue even if WhatsApp fails
        
        # Log the submission (you can add database storage here)
        print(f'Contact form submission: {name} - {email} - {phone}')
        
        return jsonify({
            'success': True,
            'message': 'Thank you! We have received your details and will contact you soon.'
        }), 200
        
    except Exception as e:
        print(f'Error processing contact form: {str(e)}')
        return jsonify({
            'error': 'Failed to send message. Please try again or contact us directly.'
        }), 500

@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'healthy'}), 200

if __name__ == '__main__':
    port = int(os.getenv('PORT', 5000))
    app.run(debug=False, host='0.0.0.0', port=port)
