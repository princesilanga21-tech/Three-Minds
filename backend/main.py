
from http.server import BaseHTTPRequestHandler, HTTPServer
import json

class ThreeMindsServer(BaseHTTPRequestHandler):

    def send_json(self, status, data):
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.send_header("Access-Control-Allow-Methods", "POST, OPTIONS")
        self.end_headers()
        self.wfile.write(json.dumps(data).encode())

    def do_OPTIONS(self):
        self.send_json(200, {"status": "ready"})

    def do_GET(self):
        self.send_json(200, {
            "project": "THREE MINDS",
            "version": "0.3",
            "status": "backend prototype running"
        })

    def do_POST(self):
        if self.path != "/chat":
            return self.send_json(404, {"error": "Not found"})

        length = int(self.headers.get("Content-Length", 0))
        data = json.loads(self.rfile.read(length))

        message = data.get("message", "").strip()

        if not message:
            return self.send_json(400, {"error": "Message required"})

        self.send_json(200, {
            "message": message,
            "status": "received",
            "next_stage": "AI integration"
        })

if __name__ == "__main__":
    server = HTTPServer(("0.0.0.0", 8000), ThreeMindsServer)
    print("THREE MINDS backend started!")
    server.serve_forever()
