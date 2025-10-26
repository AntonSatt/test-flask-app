"""
Simple Flask Test App for Py-PaaS
A basic web application to test deployment
"""

from flask import Flask, render_template_string
import datetime
import socket

app = Flask(__name__)

# HTML template
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="sv">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Test Flask App</title>
    <style>
        body {
            font-family: 'Arial', sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            display: flex;
            justify-content: center;
            align-items: center;
            min-height: 100vh;
            margin: 0;
            padding: 20px;
        }
        .container {
            background: rgba(255, 255, 255, 0.1);
            backdrop-filter: blur(10px);
            border-radius: 20px;
            padding: 40px;
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
            text-align: center;
            max-width: 600px;
        }
        h1 {
            font-size: 3em;
            margin: 0 0 20px 0;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
        }
        .emoji {
            font-size: 4em;
            margin: 20px 0;
        }
        .info {
            background: rgba(0, 0, 0, 0.2);
            border-radius: 10px;
            padding: 20px;
            margin: 20px 0;
            text-align: left;
        }
        .info p {
            margin: 10px 0;
            font-size: 1.1em;
        }
        .success {
            background: rgba(40, 167, 69, 0.3);
            border: 2px solid #28a745;
            border-radius: 10px;
            padding: 15px;
            margin: 20px 0;
        }
        a {
            color: #ffd700;
            text-decoration: none;
            font-weight: bold;
        }
        a:hover {
            text-decoration: underline;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="emoji">🚀</div>
        <h1>Det fungerar!</h1>
        <div class="success">
            <p><strong>✅ Deployment lyckades!</strong></p>
            <p>Din Flask-app körs via Py-PaaS</p>
        </div>
        <div class="info">
            <p><strong>📅 Tid:</strong> {{ current_time }}</p>
            <p><strong>🖥️ Hostname:</strong> {{ hostname }}</p>
            <p><strong>🐍 Framework:</strong> Flask (Python)</p>
            <p><strong>🎯 Status:</strong> Running in Docker Container</p>
        </div>
        <p style="margin-top: 30px;">
            Skapad av <strong>Team Gigachad</strong><br>
            Alexander, Anton & Vincent
        </p>
    </div>
</body>
</html>
"""

@app.route('/')
def home():
    """Main page"""
    current_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    hostname = socket.gethostname()
    
    return render_template_string(
        HTML_TEMPLATE,
        current_time=current_time,
        hostname=hostname
    )

@app.route('/health')
def health():
    """Health check endpoint"""
    return {
        'status': 'healthy',
        'timestamp': datetime.datetime.now().isoformat(),
        'service': 'test-flask-app'
    }

@app.route('/info')
def info():
    """App info endpoint"""
    return {
        'app_name': 'Test Flask App',
        'version': '1.0.0',
        'team': 'Gigachad',
        'members': ['Alexander', 'Anton', 'Vincent'],
        'deployed_via': 'Py-PaaS'
    }

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)
