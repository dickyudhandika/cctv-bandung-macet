#!/usr/bin/env python3
"""Fetch ATCS Dishub KBB's public camera catalog into kbb.json.

The page at atcs.bandungbaratkab.go.id calls GET /get-cctv and gets
{nama_cctv, alias, koordinat, link} for 58 cameras. Each link is a
datarhei-restreamer player at atcs-dishubkbb.urbanaccess.net/<uuid>.html;
the stream is the matching memfs/<uuid>.m3u8. The player config
(channels/<uuid>/config.js) declares CC BY 4.0 and author DISHUB KBB.

Only the Lembang/Padalarang subset is written. Cililin, Cipatat,
Cikalong, Batujajar and other far-flung cameras are skipped. The alias
field is untrusted (one entry contains an HTML script tag), so the id is
built from the UUID in link, never from alias.
"""
import json
import os
import re
import ssl
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
API = "https://atcs.bandungbaratkab.go.id/get-cctv"
BASE = "https://atcs-dishubkbb.urbanaccess.net"
OUT = os.path.join(HERE, "kbb.json")
UA = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
                  "(KHTML, like Gecko) Chrome/131.0 Safari/537.36",
}
UUID_RE = re.compile(r"^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$")

LEMBANG = ("LEMBANG", "BETRIX", "FARMHOUSE", "DARUL HIKAM", "UNAI", "LANGENSARI",
           "ORCHID", "PARATAG", "INTIMETAL", "GRAND HOTEL", "PASAR  LEMBANG",
           "BATAS - KOTA BDG")
PADALARANG = ("TAGOG", "CIBURUY", "CIKAMUNING", "PADALARANG", "PURABAYA", "FLYOVER",
              "GIANT", "SUNDIAL", "KBP", "GEDONG 5", "CIMAREME 1 - PADALARANG")
SKIP = ("CILILIN", "CIPATAT", "CIKALONG", "BATUJAJAR", "CANGKORAH", "CIHAMPELAS",
        "SIMPANG BBS")


def fetch_json():
    req = urllib.request.Request(API, headers=UA)
    ctx = ssl.create_default_context()
    with urllib.request.urlopen(req, timeout=30, context=ctx) as r:
        return json.load(r)


def uuid_of(link):
    path = urllib.parse.urlparse(link or "").path
    name = os.path.basename(path)
    if name.endswith(".html"):
        name = name[:-5]
    return name if UUID_RE.match(name) else ""


def classify(name):
    upper = name.upper()
    if any(word in upper for word in SKIP):
        return None
    if any(word in upper for word in LEMBANG):
        return "lembang", "Lembang (KBB)"
    if any(word in upper for word in PADALARANG):
        return "padalarang", "Padalarang (KBB)"
    return None


def coords(text):
    try:
        lat, lng = [float(part.strip()) for part in (text or "").split(",", 1)]
        return lat, lng
    except (TypeError, ValueError):
        return None, None


def main():
    data = fetch_json().get("data") or []
    print(f"{len(data)} KBB cameras in the source")
    out = []
    for cam in data:
        name = (cam.get("nama_cctv") or "").strip()
        uuid = uuid_of(cam.get("link"))
        if not uuid:
            print(f"  skip {name}: no uuid in link")
            continue
        corridor = classify(name)
        if not corridor:
            continue
        lat, lng = coords(cam.get("koordinat"))
        corridor_id, label = corridor
        out.append({
            "id": "kbb-" + uuid,
            "name": name,
            "src": f"{BASE}/memfs/{uuid}.m3u8",
            "lat": lat,
            "lng": lng,
            "regionLabel": label,
            "corridor": corridor_id,
        })
        print(f"  {corridor_id:10} {name[:46]:46} {label}")
    out.sort(key=lambda c: (c["corridor"], c["name"]))
    json.dump(out, open(OUT, "w"), indent=2, ensure_ascii=False)
    print(f"wrote {OUT}: {len(out)} cameras")
    for corridor in ("lembang", "padalarang"):
        print(f"  {corridor:10} {sum(1 for c in out if c['corridor'] == corridor)}")


if __name__ == "__main__":
    main()
