#!/usr/bin/env python3
"""Stainora Patterns MCP server (MCPize package).

Thin streamable-HTTP MCP proxy to the production MCP at
https://stainora.com/mcp so tool logic, schemas and data
stay identical to the live, tested server. Read-only tools only.
"""
import json, os
import requests
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

UPSTREAM = os.environ.get("UPSTREAM_MCP_URL", "https://stainora.com/mcp")
PORT = int(os.environ.get("PORT", "8080"))

def call_upstream(payload: bytes) -> bytes:
    r = requests.post(UPSTREAM, data=payload, timeout=30, headers={
        "Content-Type": "application/json",
        "Accept": "application/json, text/event-stream",
        "User-Agent": "stainora-patterns-mcp/1.0.0"})
    r.raise_for_status()
    body = r.content
    # Unwrap SSE framing if upstream answers as an event stream.
    if "text/event-stream" in r.headers.get("Content-Type", ""):
        for line in body.decode("utf-8", "replace").splitlines():
            if line.startswith("data:"):
                return line[5:].strip().encode()
    return body or b'{"jsonrpc":"2.0","id":null,"result":{}}'

class H(BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def _send(self, code, body, ctype="application/json"):
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers(); self.wfile.write(body)
    def do_GET(self):
        if self.path in ("/", "/health"):
            self._send(200, b'{"status":"ok","server":"stainora-patterns","tools":6}')
        else:
            self._send(404, b'{"error":"not found"}')
    def do_POST(self):
        try:
            body = self.rfile.read(int(self.headers.get("Content-Length", 0)))
            json.loads(body)  # validate JSON-RPC payload
            self._send(200, call_upstream(body))
        except Exception as e:
            self._send(502, json.dumps({"jsonrpc":"2.0","id":None,
                "error":{"code":-32000,"message":f"upstream error: {e}"}}).encode())

if __name__ == "__main__":
    ThreadingHTTPServer(("0.0.0.0", PORT), H).serve_forever()
