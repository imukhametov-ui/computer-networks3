from http.server import BaseHTTPRequestHandler, HTTPServer
import json

posts = []


class APIHandler(BaseHTTPRequestHandler):

    def send_json(self, status, data):
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(json.dumps(data).encode("utf-8"))

    def do_GET(self):
        if self.path == "/posts":
            self.send_json(200, posts)
        else:
            self.send_json(404, {"error": "Not found"})

    def do_POST(self):
        if self.path == "/posts":
            length = int(self.headers["Content-Length"])
            data = json.loads(self.rfile.read(length))
            data["id"] = len(posts) + 1
            posts.append(data)
            self.send_json(201, data)
        else:
            self.send_json(404, {"error": "Not found"})


server = HTTPServer(("127.0.0.1", 8080), APIHandler)
print("API running at http://127.0.0.1:8080")
server.serve_forever()
