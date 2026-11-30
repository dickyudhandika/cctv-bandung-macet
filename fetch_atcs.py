#!/usr/bin/env python3
"""Fetch ATCS Dishub's public camera catalog into atcs.json.

ATCS exposes three unauthenticated Ajax endpoints:
  POST /ajax/lokasi              -> intersections with coordinates
  POST /ajax/cctv-list id=<loc>  -> cameras at that intersection (HTML)
  POST /ajax/cctv-info id=<cam>  -> {name, desc, src} for one camera

The script keeps the location order, assigns each camera to a kecamatan
with build_regions.py's point-in-polygon helpers, and writes atcs.json.
"""
import json
import os
import re
import ssl
import time
import urllib.parse
import urllib.request
from collections import Counter

import build_regions as br

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = "https://atcs-dishub.bandung.go.id"
BOUND = os.path.join(HERE, "kec_osm.json")
OUT = os.path.join(HERE, "atcs.json")
HDR = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
                  "(KHTML, like Gecko) Chrome/131.0 Safari/537.36",
    "X-Requested-With": "XMLHttpRequest",
    "Origin": BASE,
    "Referer": BASE + "/",
}


def post(path, data):
    body = urllib.parse.urlencode(data).encode()
    req = urllib.request.Request(BASE + path, data=body, headers=HDR)
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8", "replace")


def load_kecs():
    if not os.path.exists(BOUND):
        return []
    kecs = []
    for f in json.load(open(BOUND)):
        polys = br.polygons_of(f["geometry"])
        xs = [p[0] for rings in polys for ring in rings for p in ring]
        ys = [p[1] for rings in polys for ring in rings for p in ring]
        kecs.append({"name": br.pretty(f["name"]), "polys": polys,
                     "bbox": (min(xs), min(ys), max(xs), max(ys))})
    return kecs


def assign_kec(lat, lng, kecs):
    try:
        x, y = float(lng), float(lat)
    except (TypeError, ValueError):
        return "Tanpa lokasi"
    for k in kecs:
        x0, y0, x1, y1 = k["bbox"]
        if x0 <= x <= x1 and y0 <= y <= y1 and br.inside(k["polys"], x, y):
            return k["name"]
    if kecs:
        def dist(k):
            return min((px - x) ** 2 + (py - y) ** 2
                       for rings in k["polys"] for ring in rings for px, py in ring)
        return min(kecs, key=dist)["name"]
    return "Tanpa lokasi"


def cameras_at(html):
    seen = set()
    out = []
    for m in re.finditer(r'showStreamingModal\((\d+)\)', html):
        cid = m.group(1)
        if cid in seen:
            continue
        seen.add(cid)
        tail = html[m.end():m.end() + 900]
        name = ""
        for chunk in re.findall(r'<p class="col-sm-12 text-center">\s*(.*?)\s*</p>', tail, re.S):
            text = re.sub(r"<[^>]+>", "", chunk).strip()
            if text:
                name = text
                break
        out.append((cid, name))
    return out


def main():
    kecs = load_kecs()
    if not kecs:
        raise SystemExit("kec_osm.json missing; run fetch_kec.py first")
    locations = json.loads(post("/ajax/lokasi", {}))
    print(f"{len(locations)} ATCS locations")
    cams = []
    for loc in locations:
        loc_id = loc.get("id_lokasi")
        loc_name = loc.get("nama_lokasi", "")
        try:
            html = post("/ajax/cctv-list", {"id": loc_id})
        except Exception as e:
            print(f"  {loc_id} {loc_name}: list failed: {e}")
            continue
        for cid, name in cameras_at(html):
            try:
                info = json.loads(post("/ajax/cctv-info", {"id": cid}))
            except Exception as e:
                print(f"  {cid} {name}: info failed: {e}")
                continue
            src = info.get("src", "")
            if not src:
                print(f"  {cid} {name}: no src")
                continue
            cams.append({
                "id": cid,
                "name": info.get("name", name),
                "src": src,
                "location": loc_name,
                "lat": float(loc.get("lat_lokasi")),
                "lng": float(loc.get("lon_lokasi")),
                "kecamatan": assign_kec(loc.get("lat_lokasi"), loc.get("lon_lokasi"), kecs),
            })
            print(f"  {cid:>3} {cams[-1]['name'][:42]:42} {cams[-1]['kecamatan']}")
            time.sleep(0.3)
        time.sleep(0.3)
    json.dump(cams, open(OUT, "w"), indent=2, ensure_ascii=False)
    print(f"wrote {OUT}: {len(cams)} cameras")
    for name, n in sorted(Counter(c["kecamatan"] for c in cams).items()):
        print(f"  {name:18s} {n}")


if __name__ == "__main__":
    main()
