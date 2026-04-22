from flask import Flask, request, jsonify, send_file
import requests
import json

app = Flask(__name__)

API_KEY = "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"
MODEL = "openai/gpt-oss-120b:free"

@app.route('/')
def index():
    return send_file('index.html')

@app.route('/api/chat', methods=['POST'])
def chat():
    data = request.json
    prompt = data.get('prompt', '')
    
    try:
        response = requests.post(
            'https://openrouter.ai/api/v1/chat/completions',
            headers={
                'Content-Type': 'application/json',
                'Authorization': f'Bearer {API_KEY}'
            },
            json={
                'model': MODEL,
                'messages': [
                    {'role': 'system', 'content': 'You are a grammar tutor.'},
                    {'role': 'user', 'content': prompt}
                ],
                'temperature': 0.3,
                'max_tokens': 500
            },
            timeout=30
        )
        
        if response.ok:
            return jsonify(response.json())
        else:
            return jsonify({'error': f'API error {response.status_code}', 'text': response.text}), response.status_code
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    print("Server running at http://localhost:5000")
    print("API Key: OK")
    print("Model:", MODEL)
    app.run(port=5000, debug=False)