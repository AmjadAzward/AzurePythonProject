from http.server import BaseHTTPRequestHandler

import azure.functions as func
from function_app import health


class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        result = health(func.HttpRequest("GET", self.path, body=b""))
        self.send_response(result.status_code)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(result.get_body())
