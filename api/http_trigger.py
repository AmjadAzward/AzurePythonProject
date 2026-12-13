import json
from http.server import BaseHTTPRequestHandler

import azure.functions as func
from function_app import http_trigger


class handler(BaseHTTPRequestHandler):
    def do_POST(self):
        body = self.rfile.read(int(self.headers.get("Content-Length", 0)))
        try:
            data = json.loads(body)
            if not isinstance(data, dict) or any(
                not isinstance(value, str) for value in data.values()
            ):
                raise ValueError
        except ValueError:
            self.send_error(400, "Expected a JSON object with text fields")
            return
        result = http_trigger(func.HttpRequest("POST", self.path, body=body))
        self.send_response(result.status_code)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(result.get_body())
