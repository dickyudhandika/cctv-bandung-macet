#!/usr/bin/env python3
"""Fetch Dishub Kabupaten Bandung's public CCTV list into kab.json.

The CCTV page embeds its camera list in JavaScript: id, name, code,
owner, coordinates [lat, lng], and streamUrl. The streams live on
cctv.bandungkab.go.id under a long token path and are HLS/TS with very
low-frequency (68 s) segments. No API call is made at request time.
"""
import json
import os
import re
import ssl
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = "https://dishub.bandungkab.go.id/cctv"
OUT = os.path.join(HERE, "kab.json")
UA = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
                  "(KHTML, like Gecko) Chrome/131.0 Safari/537.36",
}
ENTRY = re.compile(
    r'\{ id: (\d+), name: "([^"]*)", code: "([^"]*)", owner: "([^"]*)", '
    r'coordinates: \[([^\]]+)\], streamUrl: "([^"]+)" \}'
)


def main():
    req = urllib.request.Request(PAGE, headers=UA)
    ctx = ssl.create_default_context()
    with urllib.request.urlopen(req, timeout=30, context=ctx) as r:
        html = r.read().decode("utf-8", "replace")
    out = []
    for m in ENTRY.finditer(html):
        cid, name, _code, _owner, coords, src = m.groups()
        try:
            lat, lng = [float(part.strip()) for part in coords.split(",", 1)]
        except ValueError:
            lat, lng = None, None
        out.append({
            "id": "kab-" + cid,
            "name": name.strip(),
            "src": src,
            "lat": lat,
            "lng": lng,
            "regionLabel": "Soreang (Kab.)",
            "corridor": "soreang",
        })
        print(f"  {out[-1]['id']:8} {out[-1]['name'][:52]:52} {lat}, {lng}")
    json.dump(out, open(OUT, "w"), indent=2, ensure_ascii=False)
    print(f"wrote {OUT}: {len(out)} cameras")


if __name__ == "__main__":
    main()
