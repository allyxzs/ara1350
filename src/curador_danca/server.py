"""server.py — local-only HTTP server (127.0.0.1:13500), stdlib only."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from .core import curate, DanceError, load_json
from .demo import run_demo
from .web import page_html

PORT = 13500

class Handler(BaseHTTPRequestHandler):
    def log_message(self, *a):  # quiet
        pass

    def _send(self, code, ctype, body):
        data = body.encode("utf-8")
        self.send_response(code)
        self.send_header("content-type", ctype)
        self.send_header("content-length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.path == "/":
            self._send(200, "text/html; charset=utf-8", page_html())
        elif self.path == "/api/health":
            self._send(200, "application/json", json.dumps({"ok": True, "agente": "ara1350", "porta": PORT}))
        elif self.path == "/api/demo":
            self._send(200, "application/json", json.dumps(run_demo()))
        else:
            self._send(404, "application/json", json.dumps({"error": "not found"}))

    def do_POST(self):
        if self.path != "/api/curate":
            return self._send(404, "application/json", json.dumps({"error": "not found"}))
        try:
            length = min(int(self.headers.get("content-length", 0)), 1_000_000)
            result = curate(load_json(self.rfile.read(length).decode("utf-8")))
            self._send(200, "application/json", json.dumps(result))
        except (DanceError, ValueError) as e:
            self._send(400, "application/json", json.dumps({"error": str(e)}))

def serve(port=PORT):
    server = ThreadingHTTPServer(("127.0.0.1", port), Handler)
    print(f"ARA 1350 Dance Curator at http://127.0.0.1:{port}/ (local only)")
    server.serve_forever()
