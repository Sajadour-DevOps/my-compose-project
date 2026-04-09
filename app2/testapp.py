from http.server import HTTPServer, BaseHTTPRequestHandler

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-type', 'text/html')
        self.end_headers()
        self.wfile.write(b"""
        <html>
        <body>
        <h1>This is another <b>Python App!</b></h1>
        <p>Running on port 5100</p>
        <p>Proxied through nginx</p>
        </body>
        </html>
        """)

    def log_message(self, format, *args):
        pass

print("Python app running on port 5100...")
HTTPServer(('0.0.0.0', 5100), Handler).serve_forever()
