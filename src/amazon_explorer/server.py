"""Local HTTP server: 127.0.0.1 only, stdlib http.server."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from .core import explore, demo_input
from .web import PAGE

PORT = 19460


def make_server(port=PORT):
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def _send(self, code, content_type, body):
            data = body.encode("utf-8")
            self.send_response(code)
            self.send_header("Content-Type", content_type)
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)

        def _json(self, code, obj):
            self._send(code, "application/json; charset=utf-8", json.dumps(obj))

        def do_GET(self):
            if self.path == "/":
                self._send(200, "text/html; charset=utf-8", PAGE)
            elif self.path == "/api/health":
                self._json(200, {"ok": True, "agente": "ara1946",
                                  "porta": self.server.server_address[1]})
            elif self.path == "/api/demo":
                self._json(200, explore(**demo_input()))
            else:
                self._json(404, {"error": "not found"})

        def do_POST(self):
            if self.path != "/api/explore":
                self._json(404, {"error": "not found"})
                return
            try:
                length = int(self.headers.get("Content-Length") or 0)
                payload = json.loads(self.rfile.read(length) or b"{}")
                self._json(200, explore(**payload))
            except Exception as err:  # validation / bad JSON
                self._json(400, {"error": str(err)})

    return ThreadingHTTPServer(("127.0.0.1", port), Handler)


def serve():
    import os
    port = int(os.environ.get("ARA_PORT") or PORT)
    server = make_server(port)
    print(f"ara1946 http://127.0.0.1:{server.server_address[1]}", flush=True)
    server.serve_forever()
