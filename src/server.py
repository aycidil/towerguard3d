"""TowerGuard 3D sıfır bağımlılıklı yerel HTTP & REST API sunucusu."""

from __future__ import annotations

import argparse
import json
import mimetypes
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

from .cli import load_sites
from .resilience import ScenarioConfig, evaluate_network


PROJECT_ROOT = Path(__file__).resolve().parent.parent
WEB_DIR = PROJECT_ROOT / "web"


class TowerGuardHandler(BaseHTTPRequestHandler):
    def log_message(self, fmt: str, *args) -> None:
        return

    def _send_json(self, data: dict, status: int = 200) -> None:
        body = json.dumps(data, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:  # noqa: N802
        parsed = urlparse(self.path)
        params = parse_qs(parsed.query)
        if parsed.path == "/api/health":
            self._send_json({"status": "ok", "service": "TowerGuard3D"})
            return
        if parsed.path == "/api/network":
            budget = float(params.get("budget", ["18000000"])[0])
            pga = float(params.get("pga", ["1.0"])[0])
            rain = float(params.get("rain", ["25.0"])[0])
            _raw, sites = load_sites()
            self._send_json(
                evaluate_network(sites, max(0.0, budget), ScenarioConfig(seismic_pga_multiplier=pga, rain_rate_mm_hr=rain))
            )
            return

        rel = "index.html" if parsed.path in ("", "/") else parsed.path.lstrip("/")
        target = (WEB_DIR / rel).resolve()
        if not str(target).startswith(str(WEB_DIR.resolve())) or not target.is_file():
            self._send_json({"error": "Not found"}, status=404)
            return
        raw_bytes = target.read_bytes()
        ctype, _ = mimetypes.guess_type(str(target))
        self.send_response(200)
        self.send_header("Content-Type", (ctype or "text/html") + "; charset=utf-8")
        self.send_header("Content-Length", str(len(raw_bytes)))
        self.end_headers()
        self.wfile.write(raw_bytes)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--port", type=int, default=8001)
    args = parser.parse_args()
    srv = ThreadingHTTPServer(("127.0.0.1", args.port), TowerGuardHandler)
    print(f"TowerGuard 3D çalışıyor: http://127.0.0.1:{args.port}")
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        srv.server_close()


if __name__ == "__main__":
    main()
