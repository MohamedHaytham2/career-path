"""مسار — a career-path recommender on the standard library.

GET  /                     the page
GET  /api/skills           every skill with its Arabic label
GET  /api/rank?skills=a,b  ranked roles for those skills
GET  /api/results          the numbers from results.json
"""
from __future__ import annotations

import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

from kb import ROLES, SKILLS
from kb import EN_ROLES, EN_SKILLS
from rank import score_roles

ROOT = Path(__file__).parent
STATIC = ROOT / "static"
PORT = 8050
RESULTS = json.loads((ROOT / "results.json").read_text(encoding="utf-8"))
TYPES = {".css": "text/css; charset=utf-8", ".js": "application/javascript; charset=utf-8",
         ".html": "text/html; charset=utf-8"}


class Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def log_message(self, *args):
        pass

    def send(self, body, status=200, ctype="application/json; charset=utf-8"):
        if isinstance(body, (dict, list)):
            body = json.dumps(body, ensure_ascii=False)
        if isinstance(body, str):
            body = body.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        url = urlparse(self.path)
        if url.path in ("/", "/index.html"):
            return self.send((STATIC / "index.html").read_bytes(), ctype=TYPES[".html"])
        if url.path.startswith("/static/"):
            target = (STATIC / url.path[len("/static/"):]).resolve()
            if not str(target).startswith(str(STATIC.resolve())) or not target.is_file():
                return self.send({"error": "not found"}, 404)
            return self.send(target.read_bytes(), ctype=TYPES.get(target.suffix, "application/octet-stream"))
        if url.path == "/api/skills":
            return self.send({"skills": [{"key": k, "label": v, "label_en": EN_SKILLS.get(k, k)} for k, v in SKILLS.items()]})
        if url.path == "/api/rank":
            raw = (parse_qs(url.query).get("skills") or [""])[0]
            picked = [s for s in raw.split(",") if s]
            roles = score_roles(picked)
            for r in roles:
                r["label_en"] = EN_ROLES.get(r["key"], r["label"])
            return self.send({"picked": picked, "roles": roles})
        if url.path == "/api/results":
            return self.send(RESULTS)
        return self.send({"error": "not found"}, 404)


def main():
    server = ThreadingHTTPServer(("127.0.0.1", PORT), Handler)
    print(f"masar on http://127.0.0.1:{PORT}")
    server.serve_forever()


if __name__ == "__main__":
    main()
