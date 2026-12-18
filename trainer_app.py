#!/usr/bin/env python3
"""Cross-platform local web app for the standalone indoor trainer."""

from __future__ import annotations

import argparse
import json
import secrets
import threading
import time
import webbrowser
from http import HTTPStatus
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

from trainer_portal import TrainerPortal


ROOT = Path(__file__).resolve().parent


class AppServer(ThreadingHTTPServer):
    def __init__(self, address):
        super().__init__(address, Handler)
        self.root = ROOT
        self.static = ROOT / "web"
        self.token = secrets.token_urlsafe(24)
        self.trainer = TrainerPortal(ROOT)


class Handler(SimpleHTTPRequestHandler):
    server: AppServer

    def log_message(self, fmt, *args):
        if not self.path.startswith("/api/session"):
            super().log_message(fmt, *args)

    def json_response(self, payload, status=HTTPStatus.OK):
        body = json.dumps(payload, ensure_ascii=False, default=str).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        parsed = urlparse(self.path)
        if parsed.path == "/api/bootstrap":
            return self.json_response({"csrf": self.server.token, **self.server.trainer.state()})
        if parsed.path == "/api/session":
            return self.json_response(self.server.trainer.session_state())
        if parsed.path == "/api/preview":
            query = parse_qs(parsed.query)
            try:
                result = self.server.trainer.workout_preview(
                    query.get("program_id", [""])[0], int(query.get("ftp", ["0"])[0])
                )
                return self.json_response(result)
            except (ValueError, RuntimeError) as exc:
                return self.json_response({"error": str(exc)}, HTTPStatus.BAD_REQUEST)
        if parsed.path == "/":
            self.path = "/index.html"
        return super().do_GET()

    def do_POST(self):
        allowed = {
            "/api/scan", "/api/device", "/api/control-profiles", "/api/start",
            "/api/stop", "/api/monitor", "/api/mario-kart", "/api/quit",
        }
        if self.path not in allowed:
            return self.json_response({"error": "Not found"}, HTTPStatus.NOT_FOUND)
        if self.headers.get("X-App-Token") != self.server.token:
            return self.json_response({"error": "Invalid local session token"}, HTTPStatus.FORBIDDEN)
        try:
            length = int(self.headers.get("Content-Length") or 0)
            payload = json.loads(self.rfile.read(length) or b"{}")
            if self.path == "/api/scan":
                return self.json_response({"devices": self.server.trainer.scan()})
            if self.path == "/api/device":
                if payload.get("action") == "delete":
                    self.server.trainer.remove_device(str(payload.get("address") or ""))
                else:
                    self.server.trainer.save_device(payload)
                return self.json_response(self.server.trainer.state())
            if self.path == "/api/control-profiles":
                self.server.trainer.save_control_profiles(payload)
                return self.json_response(self.server.trainer.state())
            if self.path == "/api/start":
                result = self.server.trainer.start_workout(
                    str(payload.get("program_id") or ""), int(payload.get("ftp") or 0)
                )
                return self.json_response(result, HTTPStatus.ACCEPTED)
            if self.path == "/api/monitor":
                return self.json_response(self.server.trainer.start_monitor(), HTTPStatus.ACCEPTED)
            if self.path == "/api/stop":
                return self.json_response(self.server.trainer.stop_workout(), HTTPStatus.ACCEPTED)
            if self.path == "/api/mario-kart":
                return self.json_response(self.server.trainer.launch_mario_kart(), HTTPStatus.ACCEPTED)
            if self.path == "/api/quit":
                self.json_response({"ok": True}, HTTPStatus.ACCEPTED)
                threading.Thread(target=self._shutdown_later, daemon=True).start()
                return
        except Exception as exc:
            return self.json_response({"error": str(exc)}, HTTPStatus.CONFLICT)

    def _shutdown_later(self):
        time.sleep(0.2)
        self.server.shutdown()

    def translate_path(self, path):
        requested = urlparse(path).path.lstrip("/") or "index.html"
        return str(self.server.static / requested)


def main() -> int:
    parser = argparse.ArgumentParser(description="Standalone indoor trainer web app")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8766)
    parser.add_argument("--no-browser", action="store_true")
    args = parser.parse_args()
    server = AppServer((args.host, args.port))
    url = f"http://{args.host}:{args.port}"
    print(f"Indoor Trainer: {url}")
    print("The app is available only on this computer. Press Ctrl+C to stop.")
    if not args.no_browser:
        threading.Timer(0.5, lambda: webbrowser.open(url)).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.trainer.shutdown()
        server.server_close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
