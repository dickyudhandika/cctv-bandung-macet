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
ATCS = os.path.join(HERE, "atcs.json")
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


def load_atcs():
    if os.path.exists(ATCS):
        try:
            return json.load(open(ATCS))
        except Exception:
            return []
    return []


def _name_key(name):
    name = re.sub(r"^\s*CCTV\s+", "", name or "", flags=re.I)
    name = re.sub(r"\(\s*IP CAM\s*\)", "", name, flags=re.I)
    return re.sub(r"\s+", " ", name).strip().upper()


def merged_cams(pelindung, atcs):
    by_name = {_name_key(a["name"]): a for a in atcs if a.get("name")}
    used = set()
    out = []
    for cam in pelindung:
        atcs_cam = by_name.get(_name_key(cam["cctv_name"]))
        streams = [{"source": "pelindung", "url": cam["stream_cctv"]}]
        if atcs_cam:
            streams.append({"source": "atcs", "url": atcs_cam["src"]})
            used.add(atcs_cam["id"])
        out.append({**cam, "streams": streams})
    for atcs_cam in atcs:
        if atcs_cam["id"] in used:
            continue
        out.append({
            "id": "atcs-" + atcs_cam["id"],
            "cctv_name": atcs_cam["name"],
            "lat": str(atcs_cam["lat"]),
            "lng": str(atcs_cam["lng"]),
            "stream_cctv": atcs_cam["src"],
            "dinas": "DISHUB",
            "source": "atcs",
            "kecamatan": atcs_cam.get("kecamatan", "Tanpa lokasi"),
            "streams": [{"source": "atcs", "url": atcs_cam["src"]}],
        })
    return out


def _fix_url(u: str) -> str:
    u = u.strip()
    if u.startswith("https:/pelindung"):
        u = "https://" + u[len("https:/"):]
    return urllib.parse.quote(u, safe=":/?&=%#@")


URI_ATTR = re.compile(r'URI="([^"]+)"')


def _proxy_url(url: str, base: str) -> str:
    if not url.startswith(("http://", "https://")):
        url = urllib.parse.urljoin(base, url)
    return "/hls?u=" + urllib.parse.quote(url, safe="")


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


def _head_size(url):
    req = urllib.request.Request(url, headers=UA, method="HEAD")
    with urllib.request.urlopen(req, timeout=12, context=CTX) as r:
        return int(r.headers.get("Content-Length", 0))


def _get_size(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=12, context=CTX) as r:
        data = r.read(65536)
        return max(len(data), int(r.headers.get("Content-Length", 0) or 0))


def _manifest_text(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=12, context=CTX) as r:
        return r.read(16000).decode("utf-8", "replace")


def check_stream(url):
    try:
        text = _manifest_text(url)
        if not text.startswith("#EXTM3U"):
            return False
        base = url.rsplit("/", 1)[0] + "/"
        lines = [l.strip() for l in text.splitlines() if l.strip()]
        if "#EXT-X-STREAM-INF" in text:
            variants = [l for l in lines if not l.startswith("#")]
            if not variants:
                return False
            child = variants[0]
            child_url = child if child.startswith("http") else urllib.parse.urljoin(base, child)
            text = _manifest_text(child_url)
            base = child_url.rsplit("/", 1)[0] + "/"
        m = re.search(r'#EXT-X-MAP:URI="([^"]+)"', text)
        if m:
            init = m.group(1)
            init_url = init if init.startswith("http") else urllib.parse.urljoin(base, init)
            if _get_size(init_url) <= 0:
                return False
        segs = [l for l in text.splitlines() if l.strip() and not l.startswith("#")]
        if not segs:
            return False
        seg = segs[-1]
        seg_url = seg if seg.startswith("http") else urllib.parse.urljoin(base, seg)
        if m:
            return _get_size(seg_url) > 4096
        return _head_size(seg_url) > 4096
    except Exception:
        return False


def check_one(cam):
    streams = cam.get("streams") or [{"url": cam["stream_cctv"]}]
    sources = [check_stream(s.get("url", "")) for s in streams]
    return cam["id"], {"live": any(sources), "sources": sources}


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
            cams = merged_cams(load_cams(force=qs.get("refresh") == ["1"]), load_atcs())
            live = check_live(cams, max_age=0 if qs.get("recheck") == ["1"] else 300)
            regions = load_regions()
            members = corridors_by_camera(load_corridors())
            out = []
            for c in cams:
                entry = live.get(c["id"]) or {}
                sources = entry.get("sources") or []
                streams = [{**s, "live": bool(sources[i]) if i < len(sources) else False}
                           for i, s in enumerate(c.get("streams", []))]
                out.append({**c, "live": bool(entry.get("live")),
                            "streams": streams,
                            "kecamatan": c.get("kecamatan") or regions.get(c["id"], "Tanpa lokasi"),
                            "corridors": members.get(c["id"], [])})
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
                        lines.append(_proxy_url(s, base))
                    elif "URI=" in line:
                        lines.append(URI_ATTR.sub(lambda m: 'URI="' + _proxy_url(m.group(1), base) + '"', line))
                    else:
                        lines.append(line)
                return self._send(200, "\n".join(lines).encode(), "application/vnd.apple.mpegurl")
            return self._send(200, data, ctype or "video/mp2t")

        return self._send(404, b"not found", "text/plain")


def main():
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8765
    print(f"fetching camera list…", flush=True)
    cams = merged_cams(load_cams(), load_atcs())
    print(f"{len(cams)} cameras listed", flush=True)
    print(f"wall running at http://localhost:{port}", flush=True)
    ThreadingHTTPServer(("127.0.0.1", port), Handler).serve_forever()


if __name__ == "__main__":
    main()
