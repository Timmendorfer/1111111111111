import http.server
import socketserver
import json
import urllib.request
import urllib.parse

PORT = 8080

class ProxyHandler(http.server.BaseHTTPRequestHandler):
    def do_POST(self):
        if self.path == '/chat':
            content_length = int(self.headers.get('Content-Length', 0))
            body = self.rfile.read(content_length)
            data = json.loads(body)
            prompt = data.get('prompt', '')
            
            api_key = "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"
            
            req_data = json.dumps({
                "model": "openai/gpt-oss-120b:free",
                "messages": [
                    {"role": "system", "content": "You are a grammar tutor. Reply ONLY with JSON."},
                    {"role": "user", "content": prompt}
                ],
                "temperature": 0.3,
                "max_tokens": 500
            }).encode('utf-8')
            
            req = urllib.request.Request(
                'https://openrouter.ai/api/v1/chat/completions',
                data=req_data,
                headers={
                    'Content-Type': 'application/json',
                    'Authorization': 'Bearer ' + api_key
                },
                method='POST'
            )
            
            try:
                with urllib.request.urlopen(req, timeout=30) as response:
                    result = response.read()
                    self.send_response(200)
                    self.send_header('Content-Type', 'application/json')
                    self.send_header('Access-Control-Allow-Origin', '*')
                    self.end_headers()
                    self.wfile.write(result)
            except Exception as e:
                self.send_response(500)
                self.send_header('Content-Type', 'application/json')
                self.send_header('Access-Control-Allow-Origin', '*')
                self.end_headers()
                self.wfile.write(json.dumps({'error': str(e)}).encode())
        else:
            self.send_response(404)
            self.end_headers()
    
    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()

with socketserver.TCPServer(('', PORT), ProxyHandler) as httpd:
    print(f"Proxy running at http://localhost:{PORT}")
    httpd.serve_forever()