from flask import Flask, request, jsonify, render_template_string
import requests
import json

app = Flask(__name__)

API_KEY = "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"
MODEL = "openai/gpt-oss-120b:free"

HTML = open('index.html', 'r', encoding='utf-8').read()

@app.route('/')
def index():
    return render_template_string(HTML)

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
                    {'role': 'system', 'content': 'You are a grammar tutor. Reply ONLY with JSON, no markdown.'},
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
            return jsonify({'error': response.text}), response.status_code
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/test', methods=['POST'])
def test():
    try:
        response = requests.post(
            'https://openrouter.ai/api/v1/chat/completions',
            headers={
                'Content-Type': 'application/json',
                'Authorization': f'Bearer {API_KEY}'
            },
            json={
                'model': MODEL,
                'messages': [{'role': 'user', 'content': 'Hi'}],
                'max_tokens': 10
            },
            timeout=10
        )
        return jsonify({'status': response.status_code, 'ok': response.ok})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    print("Server running at http://localhost:5000")
    app.run(port=5000, debug=True)