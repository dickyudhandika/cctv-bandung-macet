#!/usr/bin/env python3
"""Fetch kecamatan boundary polygons for Kota Bandung from Nominatim (OSM).

GADM's ADM3 GeoJSON is far too coarse (10-27 vertices per district), so borders
land in the wrong place. OSM relations carry full detail.
"""
import json, os, time, urllib.parse, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "kec_osm.json")
UA = {"User-Agent": "cctv-wall/1.0 (personal dashboard; dicky@ddky.design)"}

NAMES = [
    "Andir", "Antapani", "Arcamanik", "Astanaanyar", "Babakan Ciparay",
    "Bandung Kidul", "Bandung Kulon", "Bandung Wetan", "Batununggal",
    "Bojongloa Kaler", "Bojongloa Kidul", "Buahbatu", "Cibiru",
    "Cibeunying Kaler", "Cibeunying Kidul", "Cicendo", "Cidadap", "Cinambo",
    "Coblong", "Gedebage", "Kiaracondong", "Lengkong", "Mandalajati",
    "Panyileukan", "Rancasari", "Regol", "Sukajadi", "Sukasari",
    "Sumur Bandung", "Ujung Berung",
]


def fetch(name):
    q = urllib.parse.urlencode({
        "q": f"Kecamatan {name}, Kota Bandung, Jawa Barat",
        "format": "json", "limit": 3, "polygon_geojson": 1,
    })
    req = urllib.request.Request("https://nominatim.openstreetmap.org/search?" + q, headers=UA)
    with urllib.request.urlopen(req, timeout=40) as r:
        res = json.load(r)
    for item in res:
        if item.get("class") == "boundary" and item.get("type") == "administrative":
            g = item.get("geojson") or {}
            if g.get("type") in ("Polygon", "MultiPolygon"):
                return {"name": name, "osm_id": item["osm_id"],
                        "display": item["display_name"], "geometry": g}
    return None


def main():
    out = []
    for i, n in enumerate(NAMES, 1):
        try:
            item = fetch(n)
        except Exception as e:
            item = None
            print(f"{i:2d} {n:20s} FAIL {e}", flush=True)
        if item:
            polys = [item["geometry"]["coordinates"]] if item["geometry"]["type"] == "Polygon" \
                else item["geometry"]["coordinates"]
            pts = sum(len(r) for p in polys for r in p)
            print(f"{i:2d} {n:20s} rel {item['osm_id']}  polys={len(polys)} pts={pts}", flush=True)
            out.append(item)
        elif item is None:
            print(f"{i:2d} {n:20s} not found", flush=True)
        time.sleep(1.1)
    json.dump(out, open(OUT, "w"))
    print(f"wrote {OUT} with {len(out)} polygons")


if __name__ == "__main__":
    main()
