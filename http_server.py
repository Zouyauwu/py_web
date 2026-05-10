from http.server import BaseHTTPRequestHandler, HTTPServer

class handler(BaseHTTPRequestHandler): 
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"Hello, World!")

server = HTTPServer(('localhost',8000) , handler)
print("Server is running at http://localhost:8000")
server.serve_forever()