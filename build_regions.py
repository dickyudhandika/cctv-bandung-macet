#!/usr/bin/env python3
"""Assign every CCTV to a kecamatan using OSM boundaries (fetch_kec.py output)."""
import json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
BOUND = os.path.join(HERE, "kec_osm.json")
CAMS = os.path.join(HERE, "cams.json")
OUT = os.path.join(HERE, "regions.json")


def polygons_of(geom):
    t, c = geom["type"], geom["coordinates"]
    return [c] if t == "Polygon" else c


def in_ring(x, y, ring):
    inside = False
    j = len(ring) - 1
    for i in range(len(ring)):
        xi, yi = ring[i][0], ring[i][1]
        xj, yj = ring[j][0], ring[j][1]
        if (yi > y) != (yj > y) and x < (xj - xi) * (y - yi) / (yj - yi + 1e-18) + xi:
            inside = not inside
        j = i
    return inside


def inside(polys, x, y):
    for rings in polys:
        if in_ring(x, y, rings[0]) and not any(in_ring(x, y, h) for h in rings[1:]):
            return True
    return False


def pretty(name):
    name = name.replace("Astanaanyar", "Astana Anyar")
    return re.sub(r"(?<=[a-z])(?=[A-Z])", " ", name)


def main():
    kecs = []
    for f in json.load(open(BOUND)):
        polys = polygons_of(f["geometry"])
        xs = [p[0] for rings in polys for ring in rings for p in ring]
        ys = [p[1] for rings in polys for ring in rings for p in ring]
        kecs.append({
            "name": pretty(f["name"]),
            "polys": polys,
            "bbox": (min(xs), min(ys), max(xs), max(ys)),
        })
    print(f"{len(kecs)} kecamatan polygons")

    cams = json.load(open(CAMS))
    out, outside, noloc = {}, [], []
    for cam in cams:
        try:
            x, y = float(cam["lng"]), float(cam["lat"])
        except (TypeError, ValueError):
            noloc.append(cam)
            out[cam["id"]] = "Tanpa lokasi"
            continue
        hit = None
        for k in kecs:
            x0, y0, x1, y1 = k["bbox"]
            if x0 <= x <= x1 and y0 <= y <= y1 and inside(k["polys"], x, y):
                hit = k["name"]
                break
        if not hit:
            outside.append((cam["cctv_name"], x, y))
            def dist(k):
                return min((px - x) ** 2 + (py - y) ** 2
                           for rings in k["polys"] for ring in rings for px, py in ring)
            hit = min(kecs, key=dist)["name"]
        out[cam["id"]] = hit

    from collections import Counter
    c = Counter(out.values())
    print(f"assigned {len(out)} | outside all polygons (nearest-border fallback): {len(outside)} | no coords: {len(noloc)}")
    for name, n in sorted(c.items(), key=lambda kv: (-kv[1], kv[0])):
        print(f"  {name:18s} {n}")
    for name, x, y in outside:
        print("  outside:", name, x, y)
    json.dump(out, open(OUT, "w"), indent=1)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
