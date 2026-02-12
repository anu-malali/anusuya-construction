from flask import Flask, request, jsonify
from flask_cors import CORS
import resend
import os
from datetime import datetime

app = Flask(__name__)
# Enable CORS for all routes and origins
CORS(app, resources={r"/*": {"origins": "*"}})

# Resend API Key (from Railway environment variables)
resend.api_key = os.getenv('RESEND_API_KEY')
ADMIN_EMAIL = 'sachinningasani1234@gmail.com'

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
        
        # Format the Email message HTML
        email_html = f"""
        <h2>New Quote Request - Anusuya Construction</h2>
        <p><strong>Name:</strong> {name}</p>
        <p><strong>Email:</strong> {email}</p>
        <p><strong>Phone:</strong> <a href="tel:{phone}">{phone}</a></p>
        <h3>Message:</h3>
        <p>{message}</p>
        <br>
        <p><em>Received at: {datetime.now().strftime('%d-%m-%Y %I:%M %p')}</em></p>
        """
        
        # Send Email using Resend
        if resend.api_key:
            try:
                r = resend.Emails.send({
                    "from": "Anusuya Construction <onboarding@resend.dev>",
                    "to": [ADMIN_EMAIL],
                    "subject": f"New Quote Request from {name}",
                    "html": email_html
                })
                print(f"Email sent successfully: {r}")
                    
            except Exception as e:
                print(f'Error sending Email: {str(e)}')
                # Continue even if email fails, but log it
        else:
            print("RESEND_API_KEY not found in environment variables")
        
        # Log the submission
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
