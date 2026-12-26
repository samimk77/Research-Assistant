"""Small local web server for the research pipeline UI."""

from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
from urllib.parse import urlparse

from pipeline import run_research_pipeline


ROOT = Path(__file__).resolve().parent
WEB_ROOT = ROOT / "web"


class ResearchHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(WEB_ROOT), **kwargs)

    def do_POST(self):
        if urlparse(self.path).path != "/api/research":
            self.send_error(404)
            return

        try:
            length = int(self.headers.get("Content-Length", "0"))
            payload = json.loads(self.rfile.read(length))
            topic = str(payload.get("topic", "")).strip()
            if not topic:
                self._json_response(400, {"error": "Enter a research topic."})
                return

            result = run_research_pipeline(topic)
            self._json_response(200, result)
        except Exception as exc:
            self._json_response(500, {"error": str(exc)})

    def _json_response(self, status, data):
        body = json.dumps(data, ensure_ascii=False, default=str).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    address = ("127.0.0.1", 8000)
    print(f"Research UI available at http://{address[0]}:{address[1]}")
    ThreadingHTTPServer(address, ResearchHandler).serve_forever()
