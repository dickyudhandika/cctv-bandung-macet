#!/usr/bin/env python3
"""Local wall viewer for Bandung public CCTV (pelindung.bandung.go.id).

Why a proxy: the stream host only sends Access-Control-Allow-Origin:
https://pelindung.bandung.go.id, so hls.js on localhost cannot read the
manifests directly. This server fetches manifests/segments server-side and
re-serves them same-origin.

Run:  python3 server.py [port]   (default 8765)
"""
import json
import os
import re
import ssl
import sys
import threading
import time
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HERE = os.path.dirname(os.path.abspath(__file__))
API = "https://pelindung.bandung.go.id:8443/api/cek"
UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
                    "(KHTML, like Gecko) Chrome/131.0 Safari/537.36"}
CTX = ssl.create_default_context()
CTX.check_hostname = False
CTX.verify_mode = ssl.CERT_NONE

CACHE = os.path.join(HERE, "cams.json")
REGIONS = os.path.join(HERE, "regions.json")
CORRIDORS = os.path.join(HERE, "corridors.json")
_lock = threading.Lock()
_state = {"cams": None, "live": {}, "checked_at": 0}


def load_regions():
    if os.path.exists(REGIONS):
        try:
            return json.load(open(REGIONS))
        except Exception:
            return {}
    return {}


def load_corridors():
    if os.path.exists(CORRIDORS):
        try:
            return json.load(open(CORRIDORS))
        except Exception:
            return []
    return []


def corridors_by_camera(corridors):
    members = {}
    for corridor in corridors:
        for camera_id in corridor.get("cameras", []):
            members.setdefault(camera_id, []).append(corridor["id"])
    return members


def _fix_url(u: str) -> str:
    u = u.strip()
    if u.startswith("https:/pelindung"):
        u = "https://" + u[len("https:/"):]
    return urllib.parse.quote(u, safe=":/?&=%#@")


def load_cams(force: bool = False):
    with _lock:
        if _state["cams"] and not force:
            return _state["cams"]
    data = None
    if not force and os.path.exists(CACHE) and time.time() - os.path.getmtime(CACHE) < 3600:
        try:
            data = json.load(open(CACHE))
        except Exception:
            data = None
    if data is None:
        req = urllib.request.Request(API, headers=UA)
        with urllib.request.urlopen(req, timeout=30, context=CTX) as r:
            data = json.load(r)
        json.dump(data, open(CACHE, "w"))
    for c in data:
        c["stream_cctv"] = _fix_url(c["stream_cctv"])
    with _lock:
        _state["cams"] = data
    return data


def check_one(cam):
    url = cam["stream_cctv"]
    try:
        req = urllib.request.Request(url, headers=UA)
        with urllib.request.urlopen(req, timeout=12, context=CTX) as r:
            text = r.read(16000).decode("utf-8", "replace")
        if not text.startswith("#EXTM3U"):
            return cam["id"], False
        segs = [l.strip() for l in text.splitlines() if l.strip() and not l.startswith("#")]
        if not segs:
            return cam["id"], False
        base = url.rsplit("/", 1)[0] + "/"
        seg = segs[-1] if segs[-1].startswith("http") else urllib.parse.urljoin(base, segs[-1])
        head = urllib.request.Request(seg, headers=UA, method="HEAD")
        with urllib.request.urlopen(head, timeout=12, context=CTX) as r:
            size = int(r.headers.get("Content-Length", 0))
        return cam["id"], size > 4096
    except Exception:
        return cam["id"], False


def check_live(cams, max_age=300):
    with _lock:
        fresh = _state["live"] and time.time() - _state["checked_at"] < max_age
        if fresh:
            return _state["live"]
    with ThreadPoolExecutor(max_workers=20) as ex:
        res = dict(ex.map(check_one, cams))
    with _lock:
        _state["live"] = res
        _state["checked_at"] = time.time()
    return res


def fetch(url, timeout=20):
    req = urllib.request.Request(url, headers=UA)
    return urllib.request.urlopen(req, timeout=timeout, context=CTX)


class Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def log_message(self, fmt, *args):
        pass

    def _send(self, code, body=b"", ctype="application/octet-stream", extra=None):
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Cache-Control", "no-store")
        for k, v in (extra or {}).items():
            self.send_header(k, v)
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(body)

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        path, qs = parsed.path, urllib.parse.parse_qs(parsed.query)

        if path == "/":
            body = open(os.path.join(HERE, "index.html"), "rb").read()
            return self._send(200, body, "text/html; charset=utf-8")

        if path == "/api/cams":
            cams = load_cams(force=qs.get("refresh") == ["1"])
            live = check_live(cams, max_age=0 if qs.get("recheck") == ["1"] else 300)
            regions = load_regions()
            members = corridors_by_camera(load_corridors())
            out = [{**c, "live": bool(live.get(c["id"])),
                    "kecamatan": regions.get(c["id"], "Tanpa lokasi"),
                    "corridors": members.get(c["id"], [])} for c in cams]
            return self._send(200, json.dumps(out).encode(), "application/json")

        if path == "/api/corridors":
            out = [{"id": c["id"], "name": c["name"]} for c in load_corridors()]
            return self._send(200, json.dumps(out).encode(), "application/json")

        if path == "/hls":
            target = (qs.get("u") or [""])[0]
            if not target.startswith(("http://", "https://")):
                return self._send(400, b"bad url", "text/plain")
            try:
                with fetch(target) as r:
                    data = r.read()
                    ctype = r.headers.get("Content-Type", "")
            except Exception as e:
                return self._send(502, str(e).encode(), "text/plain")
            if target.split("?")[0].endswith(".m3u8") or data[:7] == b"#EXTM3U":
                text = data.decode("utf-8", "replace")
                base = target.rsplit("/", 1)[0] + "/"
                lines = []
                for line in text.splitlines():
                    s = line.strip()
                    if s and not s.startswith("#"):
                        absu = s if s.startswith("http") else urllib.parse.urljoin(base, s)
                        lines.append("/hls?u=" + urllib.parse.quote(absu, safe=""))
                    else:
                        lines.append(line)
                return self._send(200, "\n".join(lines).encode(), "application/vnd.apple.mpegurl")
            return self._send(200, data, ctype or "video/mp2t")

        return self._send(404, b"not found", "text/plain")


def main():
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8765
    print(f"fetching camera list…", flush=True)
    cams = load_cams()
    print(f"{len(cams)} cameras listed", flush=True)
    print(f"wall running at http://localhost:{port}", flush=True)
    ThreadingHTTPServer(("127.0.0.1", port), Handler).serve_forever()


if __name__ == "__main__":
    main()
