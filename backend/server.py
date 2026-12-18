#!/usr/bin/env python3
"""All-in-One AI App — local test backend (prototype).

Security model:
- Binds to 127.0.0.1 only (local self-test, not public).
- AI chat goes through the registered Gemini connector helper;
  the API key never reaches the browser, code, logs, or repo.
- Rate limit: 20 chat requests / 10 minutes per client IP.
- Prompt size cap, JSON only, no file uploads, no payments, no wallet.
- Login is a CONCEPT stub: real auth (OAuth/password hashing/2FA)
  must be added before any public deployment. No passwords stored here.
"""
import json, subprocess, sys, time
from collections import defaultdict, deque
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

HELPER = Path.home() / "workspace/custom-connectors/custom.gemini/bin/gemini.py"
MODEL = "gemini-flash-latest"
RATE_LIMIT, RATE_WINDOW = 20, 600  # 20 req / 10 min / IP
MAX_PROMPT = 4000
hits = defaultdict(deque)

def rate_limited(ip):
    now = time.time(); q = hits[ip]
    while q and q[0] < now - RATE_WINDOW: q.popleft()
    if len(q) >= RATE_LIMIT: return True
    q.append(now); return False

class H(BaseHTTPRequestHandler):
    def _json(self, code, obj):
        body = json.dumps(obj).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Cache-Control", "no-store")
        self.end_headers(); self.wfile.write(body)
    def do_GET(self):
        if self.path == "/api/health":
            return self._json(200, {"ok": True, "mode": "local-prototype",
                "chat": "gemini-connector", "payments": "disabled",
                "auth": "concept-only"})
        return self._json(404, {"error": "not found"})
    def do_POST(self):
        if self.path != "/api/chat":
            return self._json(404, {"error": "not found"})
        if rate_limited(self.client_address[0]):
            return self._json(429, {"error": "rate limit: 20 requests / 10 minutes"})
        try:
            n = int(self.headers.get("Content-Length", 0))
            if n <= 0 or n > 16384: raise ValueError
            prompt = str(json.loads(self.rfile.read(n)).get("prompt", "")).strip()
            if not prompt or len(prompt) > MAX_PROMPT: raise ValueError
        except Exception:
            return self._json(400, {"error": "JSON {prompt} required, max 4000 chars"})
        try:
            r = subprocess.run([sys.executable, str(HELPER), prompt, MODEL],
                               capture_output=True, text=True, timeout=90)
            reply = r.stdout.strip()
            if r.returncode != 0 or not reply:
                return self._json(502, {"error": "AI provider unavailable"})
            return self._json(200, {"reply": reply, "model": MODEL})
        except subprocess.TimeoutExpired:
            return self._json(504, {"error": "AI provider timeout"})
    def log_message(self, fmt, *args):  # never log prompts/bodies
        sys.stderr.write("%s %s\n" % (self.command, self.path))

if __name__ == "__main__":
    print("Local prototype backend: http://127.0.0.1:8787/api/health")
    ThreadingHTTPServer(("127.0.0.1", 8787), H).serve_forever()
