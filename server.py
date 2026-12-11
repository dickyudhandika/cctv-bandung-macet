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
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import build_regions

HERE = os.path.dirname(os.path.abspath(__file__))
API = "https://pelindung.bandung.go.id:8443/api/cek"
UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
                    "(KHTML, like Gecko) Chrome/131.0 Safari/537.36"}
CTX = ssl.create_default_context()

CACHE = os.path.join(HERE, "cams.json")
REGIONS = os.path.join(HERE, "regions.json")
CORRIDORS = os.path.join(HERE, "corridors.json")
ATCS = os.path.join(HERE, "atcs.json")
KBB = os.path.join(HERE, "kbb.json")
KAB = os.path.join(HERE, "kab.json")
CIMAHI = os.path.join(HERE, "cimahi.json")
KEC = os.path.join(HERE, "kec_osm.json")
SIMPLIFY_TOLERANCE = 0.0008
ZONE_PADDING = 0.01
BOUNDS_PADDING = 0.01
HOST_PROBE_TIMEOUT = 3
HOST_PROBE_URLS = 2
_landmarks = [
    ("ALUN-ALUN", 107.6064, -6.9211),
    ("DAGO", 107.6126, -6.8990),
    ("PASTEUR", 107.5852, -6.8928),
    ("BUAHBATU", 107.6335, -6.9480),
]
_outers = [
    ("Lembang (KBB)", "kbb"),
    ("Padalarang (KBB)", "kbb"),
    ("Soreang (Kab.)", "kab"),
    ("Cimahi", "cimahi"),
]
_lock = threading.Lock()
_sweep_lock = threading.Lock()
_state = {"cams": None, "live": {}, "checked_at": 0, "regions": None}


def _read_json(path, fallback):
    try:
        with open(path) as handle:
            return json.load(handle)
    except Exception:
        return fallback


def load_regions():
    return _read_json(REGIONS, {})


def load_corridors():
    return _read_json(CORRIDORS, [])


def corridors_by_camera(corridors):
    members = {}
    for corridor in corridors:
        for camera_id in corridor.get("cameras", []):
            members.setdefault(camera_id, []).append(corridor["id"])
    return members


def load_atcs():
    return _read_json(ATCS, [])


def load_kbb():
    return _read_json(KBB, [])


def load_kab():
    return _read_json(KAB, [])


def load_cimahi():
    return _read_json(CIMAHI, [])


def _name_key(name):
    name = re.sub(r"^\s*CCTV\s+", "", name or "", flags=re.I)
    name = re.sub(r"\(\s*IP CAM\s*\)", "", name, flags=re.I)
    return re.sub(r"\s+", " ", name).strip().upper()


def _add_source(out, cameras, source, dinas):
    by_name = {_name_key(c.get("cctv_name")): c for c in out}
    for cam in cameras:
        key = _name_key(cam.get("name"))
        existing = by_name.get(key)
        if existing:
            existing["streams"].append({"source": source, "url": cam["src"]})
            continue
        new = {
            "id": cam["id"],
            "cctv_name": cam["name"],
            "lat": str(cam.get("lat", "")),
            "lng": str(cam.get("lng", "")),
            "stream_cctv": cam["src"],
            "dinas": dinas,
            "source": source,
            "kecamatan": cam.get("regionLabel", "Tanpa lokasi"),
            "regionLabel": cam.get("regionLabel", ""),
            "streams": [{"source": source, "url": cam["src"]}],
        }
        out.append(new)
        by_name[key] = new


def merged_cams(pelindung, atcs, kbb=None, kab=None, cimahi=None):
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
    _add_source(out, kbb or [], "kbb", "DISHUB KBB")
    _add_source(out, kab or [], "kab", "DISHUB KAB. BANDUNG")
    _add_source(out, cimahi or [], "cimahi", "DISKOMINFO CIMAHI")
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
        size = int(r.headers.get("Content-Length", 0))
    return size if size > 0 else _get_size(url)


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


def stream_host(url):
    return urllib.parse.urlparse(url or "").netloc


def probe_host(urls):
    for url in urls:
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=HOST_PROBE_TIMEOUT, context=CTX) as r:
                r.read(512)
            return True
        except urllib.error.HTTPError:
            return True
        except Exception:
            continue
    return False


def urls_by_host(cams):
    urls = {}
    for cam in cams:
        streams = cam.get("streams") or [{"url": cam.get("stream_cctv", "")}]
        for stream in streams:
            url = stream.get("url", "")
            host = stream_host(url)
            if not host:
                continue
            bucket = urls.setdefault(host, [])
            if len(bucket) < HOST_PROBE_URLS and url not in bucket:
                bucket.append(url)
    for bucket in urls.values():
        if len(bucket) == 1:
            bucket.append(bucket[0])
    return urls


def sweep_hosts(cams):
    urls = urls_by_host(cams)
    if not urls:
        return frozenset()
    with ThreadPoolExecutor(max_workers=min(8, len(urls))) as ex:
        results = list(ex.map(lambda item: (item[0], probe_host(item[1])), list(urls.items())))
    return frozenset(host for host, up in results if not up)


def check_one(cam, down_hosts=frozenset()):
    streams = cam.get("streams") or [{"url": cam.get("stream_cctv", "")}]
    sources = [None if stream_host(s.get("url", "")) in down_hosts else check_stream(s.get("url", ""))
               for s in streams]
    return cam["id"], {"live": any(s is True for s in sources), "sources": sources}


def stream_status(value):
    if value is None:
        return "unknown"
    return "live" if value else "offline"


def camera_status(streams):
    states = {s.get("status") for s in streams}
    if "live" in states:
        return "live"
    if "unknown" in states:
        return "unknown"
    return "offline"


def check_live(cams, max_age=300):
    def cached(since=0):
        with _lock:
            if not _state["live"]:
                return None
            if time.time() - _state["checked_at"] < max_age:
                return _state["live"]
            if since and _state["checked_at"] >= since:
                return _state["live"]
        return None

    hit = cached()
    if hit is not None:
        return hit
    started = time.time()
    with _sweep_lock:
        hit = cached(started)
        if hit is not None:
            return hit
        down = sweep_hosts(cams)
        with ThreadPoolExecutor(max_workers=20) as ex:
            res = dict(ex.map(lambda cam: check_one(cam, down), cams))
        with _lock:
            _state["live"] = res
            _state["checked_at"] = time.time()
        return res


def _rewrite_manifest(text, base):
    lines = []
    for line in text.splitlines():
        s = line.strip()
        if s and not s.startswith("#"):
            lines.append(_proxy_url(s, base))
        elif "URI=" in line:
            lines.append(URI_ATTR.sub(lambda m: 'URI="' + _proxy_url(m.group(1), base) + '"', line))
        else:
            lines.append(line)
    return "\n".join(lines)


def fetch(url, timeout=20):
    req = urllib.request.Request(url, headers=UA)
    return urllib.request.urlopen(req, timeout=timeout, context=CTX)


def _simplify_ring(points, tolerance=SIMPLIFY_TOLERANCE):
    if len(points) < 4:
        return [list(p) for p in points]
    ring = [list(p) for p in points]
    if ring[0] == ring[-1]:
        ring = ring[:-1]
    keep = [False] * len(ring)
    keep[0] = keep[-1] = True
    stack = [(0, len(ring) - 1)]
    tol2 = tolerance * tolerance
    while stack:
        start, end = stack.pop()
        if end <= start + 1:
            continue
        x1, y1 = ring[start]
        x2, y2 = ring[end]
        dx, dy = x2 - x1, y2 - y1
        span = dx * dx + dy * dy
        far, index = 0.0, None
        for i in range(start + 1, end):
            px, py = ring[i]
            if span:
                t = ((px - x1) * dx + (py - y1) * dy) / span
                t = 0.0 if t < 0 else 1.0 if t > 1 else t
                dist = (px - x1 - t * dx) ** 2 + (py - y1 - t * dy) ** 2
            else:
                dist = (px - x1) ** 2 + (py - y1) ** 2
            if dist > far:
                far, index = dist, i
        if index is not None and far > tol2:
            keep[index] = True
            stack.append((start, index))
            stack.append((index, end))
    out = [ring[i] for i, kept in enumerate(keep) if kept]
    return out + [list(out[0])]


def _convex_hull(points):
    pts = sorted({(round(float(x), 6), round(float(y), 6)) for x, y in points})
    if len(pts) < 3:
        return [[x, y] for x, y in pts]

    def cross(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])

    lower = []
    for p in pts:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)
    upper = []
    for p in reversed(pts):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)
    return [[x, y] for x, y in lower[:-1] + upper[:-1]]


def _bbox(rings):
    xs = [p[0] for ring in rings for p in ring]
    ys = [p[1] for ring in rings for p in ring]
    return [round(min(xs), 6), round(min(ys), 6), round(max(xs), 6), round(max(ys), 6)]


def _pad_ring(ring, padding=ZONE_PADDING):
    x0, y0, x1, y1 = _bbox([ring])
    if len(ring) < 3 or x1 - x0 < 1e-9 or y1 - y0 < 1e-9:
        return [[round(x0 - padding, 6), round(y0 - padding, 6)],
                [round(x1 + padding, 6), round(y0 - padding, 6)],
                [round(x1 + padding, 6), round(y1 + padding, 6)],
                [round(x0 - padding, 6), round(y1 + padding, 6)],
                [round(x0 - padding, 6), round(y0 - padding, 6)]]
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    sx = (x1 - x0 + 2 * padding) / (x1 - x0)
    sy = (y1 - y0 + 2 * padding) / (y1 - y0)
    out = [[round(cx + (x - cx) * sx, 6), round(cy + (y - cy) * sy, 6)]
           for x, y in ring]
    if out[0] != out[-1]:
        out.append(out[0])
    return out


def _ring_center(ring):
    area = cx = cy = 0.0
    for i in range(len(ring) - 1):
        x0, y0 = ring[i]
        x1, y1 = ring[i + 1]
        cross = x0 * y1 - x1 * y0
        area += cross
        cx += (x0 + x1) * cross
        cy += (y0 + y1) * cross
    if abs(area) < 1e-12:
        xs = [p[0] for p in ring]
        ys = [p[1] for p in ring]
        return [round(sum(xs) / len(xs), 6), round(sum(ys) / len(ys), 6)]
    return [round(cx / (3 * area), 6), round(cy / (3 * area), 6)]


def _slug(name):
    name = re.sub(r"\([^)]*\)", "", name)
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def _outer_zone(name, cameras):
    points = []
    for cam in cameras:
        if cam.get("regionLabel") != name:
            continue
        try:
            points.append((float(cam["lng"]), float(cam["lat"])))
        except (KeyError, TypeError, ValueError):
            continue
    ring = _pad_ring(_convex_hull(points))
    return {"id": _slug(name), "name": name, "kind": "area",
            "bbox": _bbox([ring]), "center": _ring_center(ring), "rings": [ring]}


def _build_regions_payload():
    regions = []
    for feature in _read_json(KEC, []):
        geom = feature["geometry"]
        polys = [geom["coordinates"]] if geom["type"] == "Polygon" else geom["coordinates"]
        rings = []
        for poly in polys:
            ring = _simplify_ring([list(p) for p in poly[0]])
            rings.append(ring if len(ring) >= 4 else [list(p) for p in poly[0]])
        name = build_regions.pretty(feature["name"])
        regions.append({"id": _slug(name), "name": name, "kind": "kecamatan",
                        "bbox": _bbox(rings), "center": _ring_center(rings[0]),
                        "rings": rings})
    sources = {"kbb": load_kbb(), "kab": load_kab(), "cimahi": load_cimahi()}
    for name, source in _outers:
        regions.append(_outer_zone(name, sources[source]))
    x0, y0, x1, y1 = _bbox([ring for region in regions for ring in region["rings"]])
    bounds = [round(x0 - BOUNDS_PADDING, 6), round(y0 - BOUNDS_PADDING, 6),
              round(x1 + BOUNDS_PADDING, 6), round(y1 + BOUNDS_PADDING, 6)]
    centers = {region["name"]: region["center"] for region in regions
               if region["kind"] == "area"}
    landmarks = [{"name": name, "center": [lng, lat]}
                 for name, lng, lat in _landmarks]
    for name, _ in _outers:
        center = centers.get(name)
        if center:
            landmarks.append({"name": name.split(" (")[0].upper(), "center": center})
    return {"bounds": bounds, "regions": regions, "landmarks": landmarks}


def regions_payload():
    with _lock:
        if _state["regions"] is not None:
            return _state["regions"]
    payload = _build_regions_payload()
    with _lock:
        _state["regions"] = payload
    return payload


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
            try:
                self.wfile.write(body)
            except (BrokenPipeError, ConnectionResetError):
                pass

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        path, qs = parsed.path, urllib.parse.parse_qs(parsed.query)

        if path == "/":
            body = open(os.path.join(HERE, "index.html"), "rb").read()
            return self._send(200, body, "text/html; charset=utf-8")

        if path == "/api/cams":
            cams = merged_cams(load_cams(force=qs.get("refresh") == ["1"]), load_atcs(),
                               load_kbb(), load_kab(), load_cimahi())
            live = check_live(cams, max_age=0 if qs.get("recheck") == ["1"] else 300)
            regions = load_regions()
            members = corridors_by_camera(load_corridors())
            out = []
            for c in cams:
                entry = live.get(c["id"]) or {}
                sources = list(entry.get("sources") or [])
                streams = [{**s,
                            "live": sources[i] is True if i < len(sources) else False,
                            "status": stream_status(sources[i] if i < len(sources) else False)}
                           for i, s in enumerate(c.get("streams", []))]
                status = camera_status(streams)
                out.append({**c, "live": status == "live", "status": status,
                            "streams": streams,
                            "kecamatan": c.get("kecamatan") or regions.get(c["id"], "Tanpa lokasi"),
                            "corridors": members.get(c["id"], [])})
            return self._send(200, json.dumps(out).encode(), "application/json")

        if path == "/api/corridors":
            out = [{"id": c["id"], "name": c["name"]} for c in load_corridors()]
            return self._send(200, json.dumps(out).encode(), "application/json")

        if path == "/api/regions":
            return self._send(200, json.dumps(regions_payload()).encode(), "application/json")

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
                return self._send(200, _rewrite_manifest(text, base).encode(),
                                  "application/vnd.apple.mpegurl")
            return self._send(200, data, ctype or "video/mp2t")

        return self._send(404, b"not found", "text/plain")


def main():
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8765
    print(f"fetching camera list…", flush=True)
    cams = merged_cams(load_cams(), load_atcs(), load_kbb(), load_kab(), load_cimahi())
    print(f"{len(cams)} cameras listed", flush=True)
    print(f"wall running at http://localhost:{port}", flush=True)
    ThreadingHTTPServer(("127.0.0.1", port), Handler).serve_forever()


if __name__ == "__main__":
    main()
