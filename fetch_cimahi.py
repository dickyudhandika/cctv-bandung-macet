#!/usr/bin/env python3
"""Fetch Diskominfo Kota Cimahi's public CCTV list into cimahi.json.

The CCTV page calls GET /api/v1/channels and gets 17 active channels with
a channel number and a name, but no coordinates. Its player is go2rtc's
WebRTC/MSE page (rtc/stream.html); the same origin also serves HLS at
rtc/api/stream.m3u8?src=<channel>, which is what the wall proxies.

Coordinates are maintained by hand from the named intersections. A new
channel with no coordinate is skipped with a warning rather than placed
at a wrong spot.

Never request or store rtc/api/streams: it exposes internal RTSP source
URLs with embedded credentials. Only the public HLS endpoint is used.
"""
import json
import os
import ssl
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
API = "https://demo-cctv.cimahikota.go.id/api/v1/channels"
STREAM = "https://demo-cctv.cimahikota.go.id/rtc/api/stream.m3u8?src={}"
OUT = os.path.join(HERE, "cimahi.json")
UA = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
                  "(KHTML, like Gecko) Chrome/131.0 Safari/537.36",
}

# channel -> (lat, lng), from OpenStreetMap/Nominatim on 2026-12-02.
# Several cameras share one intersection; the map stacks them with "+N".
COORDS = {
    20: (-6.910322, 107.562214),   # Jl. Kebon Kopi 1
    21: (-6.910322, 107.562214),   # Jl. Kebon Kopi 2
    40: (-6.891663, 107.541743),   # Mahardika / Tugu Tangan Baros 40
    41: (-6.891663, 107.541743),   # Mahardika / Tugu Tangan Baros 41
    42: (-6.891663, 107.541743),   # Mahardika / Tugu Tangan Baros 42
    46: (-6.878120, 107.549373),   # Simpang Cihanjuang, depan BJB
    47: (-6.878509, 107.539515),   # Cimahi Mall
    50: (-6.865654, 107.538779),   # Sangkuriang
    115: (-6.873191, 107.542305),  # Simpang Alun-Alun Gandawijaya 1
    116: (-6.873191, 107.542305),  # Simpang Alun-Alun Gandawijaya 2
    117: (-6.873191, 107.542305),  # Simpang Alun-Alun Gandawijaya 3
    120: (-6.869864, 107.543467),  # Pasar Atas
    122: (-6.874600, 107.541000),  # Bunderan Pemkot 2
    123: (-6.874600, 107.541000),  # Bunderan Pemkot 1
    133: (-6.861047, 107.547521),  # Simpang Citeureup
    135: (-6.879879, 107.536300),  # Armed 1
    195: (-6.879879, 107.536300),  # Armed 2
}


def main():
    req = urllib.request.Request(API, headers=UA)
    ctx = ssl.create_default_context()
    with urllib.request.urlopen(req, timeout=30, context=ctx) as r:
        data = json.load(r)
    out = []
    for cam in data:
        if not cam.get("is_active"):
            continue
        channel = cam.get("channel")
        if channel not in COORDS:
            print(f"  SKIP ch{channel}: no coordinate for {cam.get('name')}")
            continue
        lat, lng = COORDS[channel]
        out.append({
            "id": f"cimahi-{channel}",
            "name": (cam.get("name") or "").strip(),
            "src": STREAM.format(channel),
            "lat": lat,
            "lng": lng,
            "regionLabel": "Cimahi",
            "corridor": "cimahi",
        })
        print(f"  cimahi-{channel:<4} {out[-1]['name'][:56]:56} {lat}, {lng}")
    json.dump(out, open(OUT, "w"), indent=2, ensure_ascii=False)
    print(f"wrote {OUT}: {len(out)} cameras")


if __name__ == "__main__":
    main()
