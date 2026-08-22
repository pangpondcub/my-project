import json
import os
import ssl
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.request import Request, urlopen

PVE_URL = os.environ.get("PVE_URL", "").rstrip("/")
PVE_NODE = os.environ.get("PVE_NODE", "pve")
PVE_TOKEN = os.environ.get("PVE_TOKEN", "")
ALLOW_ORIGIN = os.environ.get("ALLOW_ORIGIN", "*")
VERIFY_TLS = os.environ.get("VERIFY_TLS", "false").lower() == "true"
LISTEN_HOST = os.environ.get("LISTEN_HOST", "0.0.0.0")
LISTEN_PORT = int(os.environ.get("LISTEN_PORT", "8110"))
SSL_CONTEXT = None if VERIFY_TLS else ssl._create_unverified_context()

def get_proxmox(path):
    if not PVE_URL or not PVE_TOKEN:
        raise RuntimeError("PVE_URL and PVE_TOKEN are required")
    request = Request(PVE_URL + path, headers={"Authorization": "PVEAPIToken=" + PVE_TOKEN})
    with urlopen(request, context=SSL_CONTEXT, timeout=8) as response:
        return json.load(response)["data"]

def node_status():
    node = get_proxmox(f"/api2/json/nodes/{PVE_NODE}/status")
    return {"cpu": node.get("cpu", 0), "memory": node.get("memory", {})}

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path.split("?", 1)[0] != "/status":
            self.send_response(404); self.end_headers(); return
        try:
            body = json.dumps(node_status()).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Access-Control-Allow-Origin", ALLOW_ORIGIN)
            self.send_header("Cache-Control", "no-store")
            self.end_headers(); self.wfile.write(body)
        except Exception:
            self.send_response(502)
            self.send_header("Content-Type", "application/json")
            self.send_header("Access-Control-Allow-Origin", ALLOW_ORIGIN)
            self.end_headers(); self.wfile.write(b'{"error":"Proxmox status unavailable"}')
    def log_message(self, *_):
        return

ThreadingHTTPServer((LISTEN_HOST, LISTEN_PORT), Handler).serve_forever()
