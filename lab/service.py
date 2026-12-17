"""Read-only, loopback-only practice API for a fictional order."""
import csv
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
import socket
from contextlib import contextmanager
from threading import Thread

LAB = Path(__file__).resolve().parent
HOST = "127.0.0.1"
START = 30


def sample():
    with (LAB / "scans.csv").open(newline="", encoding="utf-8") as file:
        return [(row["movement_id"], int(row["quantity"]))
                for row in csv.DictReader(file) if row["order_id"] == "58"]


class Orders(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/health":
            self.reply(200, {"status": "ok"})
        elif self.path == "/orders/58":
            from stock import remaining_stock
            stock = remaining_stock(START, sample())
            self.reply(200, {"order": 58, "stock": stock})
        else:
            self.reply(404, {"error": "not found"})

    def do_HEAD(self):
        self.do_GET()

    def reply(self, status, data):
        body = json.dumps(data).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(body)

    def log_message(self, fmt, *args):
        # Do not log request headers, query strings or client details.
        pass


@contextmanager
def practice_server():
    # The OS chooses two unused ports. Only one listens. No existing app is stopped.
    with ThreadingHTTPServer((HOST, 0), Orders) as server, socket.socket() as idle:
        idle.bind((HOST, 0))
        worker = Thread(target=server.serve_forever, kwargs={"poll_interval": 0.05},
                        daemon=True)
        worker.start()
        try:
            yield server.server_port, idle.getsockname()[1]
        finally:
            server.shutdown()
            worker.join()
