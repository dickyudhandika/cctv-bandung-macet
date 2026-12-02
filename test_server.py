#!/usr/bin/env python3
"""Tests for the region geometry contract and GET /api/regions."""
import json
import threading
import unittest
import urllib.parse
import urllib.request
from http.server import ThreadingHTTPServer

import build_regions
import server


def load(path):
    with open(path) as handle:
        return json.load(handle)


def outer_rings(geom):
    polys = [geom["coordinates"]] if geom["type"] == "Polygon" else geom["coordinates"]
    return [poly[0] for poly in polys]


class SimplifyRingTest(unittest.TestCase):
    def test_keeps_square_corners_and_closes(self):
        square = [[0.0, 0.0], [1.0, 0.0], [1.0, 1.0], [0.0, 1.0], [0.0, 0.0]]
        self.assertEqual(server._simplify_ring(square), square)

    def test_collapses_collinear_points(self):
        line = [[107.0 + i * 0.00001, -6.9] for i in range(50)]
        out = server._simplify_ring(line + [line[0]])
        self.assertEqual(len(out), 3)
        self.assertEqual(out[0], out[-1])

    def test_short_ring_passes_through(self):
        ring = [[0.0, 0.0], [1.0, 0.0], [0.0, 1.0]]
        self.assertEqual(server._simplify_ring(ring), ring)

    def test_closed_output_for_every_kecamatan(self):
        for feature in load(server.KEC):
            for ring in outer_rings(feature["geometry"]):
                out = server._simplify_ring([list(p) for p in ring])
                self.assertGreaterEqual(len(out), 3)
                self.assertEqual(out[0], out[-1])


class NamingTest(unittest.TestCase):
    def test_pretty_matches_regions_json_labels(self):
        names = {r["name"] for r in server.regions_payload()["regions"]
                 if r["kind"] == "kecamatan"}
        for label in set(load(server.REGIONS).values()):
            if label != "Tanpa lokasi":
                self.assertIn(label, names)

    def test_all_thirty_kecamatan_are_present(self):
        names = [r["name"] for r in server.regions_payload()["regions"]
                 if r["kind"] == "kecamatan"]
        self.assertEqual(len(names), 30)
        self.assertIn("Astana Anyar", names)
        self.assertEqual(len(names), len(set(names)))

    def test_ids_are_kebab_case_and_unique(self):
        regions = server.regions_payload()["regions"]
        ids = [r["id"] for r in regions]
        self.assertEqual(len(ids), len(set(ids)))
        for region in regions:
            self.assertRegex(region["id"], r"^[a-z0-9]+(-[a-z0-9]+)*$")


class OuterZoneTest(unittest.TestCase):
    def test_zones_cover_their_cameras(self):
        payload = {r["name"]: r for r in server.regions_payload()["regions"]
                   if r["kind"] == "area"}
        for name, path in (("Lembang (KBB)", server.KBB),
                           ("Padalarang (KBB)", server.KBB),
                           ("Soreang (Kab.)", server.KAB),
                           ("Cimahi", server.CIMAHI)):
            zone = payload[name]
            x0, y0, x1, y1 = zone["bbox"]
            for cam in load(path):
                if cam.get("regionLabel") != name:
                    continue
                self.assertLessEqual(x0, float(cam["lng"]))
                self.assertLessEqual(float(cam["lng"]), x1)
                self.assertLessEqual(y0, float(cam["lat"]))
                self.assertLessEqual(float(cam["lat"]), y1)
            self.assertGreaterEqual(len(zone["rings"][0]), 4)
            cx, cy = zone["center"]
            self.assertTrue(x0 <= cx <= x1 and y0 <= cy <= y1)

    def test_stacked_coordinates_stay_clickable(self):
        shared = [{"regionLabel": "Soreang (Kab.)", "lng": 107.5538, "lat": -6.9990}] * 6
        zone = server._outer_zone("Soreang (Kab.)", shared)
        x0, y0, x1, y1 = zone["bbox"]
        self.assertGreaterEqual(x1 - x0, 2 * server.ZONE_PADDING - 1e-6)
        self.assertGreaterEqual(y1 - y0, 2 * server.ZONE_PADDING - 1e-6)


class RegionsPayloadTest(unittest.TestCase):
    def test_counts_bounds_and_landmarks(self):
        payload = server.regions_payload()
        self.assertEqual(len(payload["regions"]), 34)
        self.assertEqual(len(payload["bounds"]), 4)
        x0, y0, x1, y1 = payload["bounds"]
        self.assertLess(x0, x1)
        self.assertLess(y0, y1)
        labels = [landmark["name"] for landmark in payload["landmarks"]]
        self.assertEqual(labels, ["ALUN-ALUN", "DAGO", "PASTEUR", "BUAHBATU",
                                  "LEMBANG", "PADALARANG", "SOREANG", "CIMAHI"])

    def test_payload_is_simplified_and_still_accurate(self):
        original = 0
        worst = 0.0
        by_name = {build_regions.pretty(f["name"]): f for f in load(server.KEC)}
        for region in server.regions_payload()["regions"]:
            if region["kind"] != "kecamatan":
                continue
            rings = outer_rings(by_name[region["name"]]["geometry"])
            original += sum(len(ring) for ring in rings)
            xs = [p[0] for ring in rings for p in ring]
            ys = [p[1] for ring in rings for p in ring]
            expected = [min(xs), min(ys), max(xs), max(ys)]
            worst = max(worst, max(abs(a - b) for a, b in zip(expected, region["bbox"])))
        self.assertLess(sum(len(r) for g in server.regions_payload()["regions"]
                            for r in g["rings"]), original / 4)
        self.assertLessEqual(worst, server.SIMPLIFY_TOLERANCE + 1e-5)

    def test_camera_labels_are_covered(self):
        names = {r["name"] for r in server.regions_payload()["regions"]}
        cams = server.merged_cams(load(server.CACHE), load(server.ATCS),
                                  load(server.KBB), load(server.KAB), load(server.CIMAHI))
        for cam in cams:
            label = cam.get("kecamatan") or load(server.REGIONS).get(cam["id"], "Tanpa lokasi")
            self.assertTrue(label == "Tanpa lokasi" or label in names, label)


class CimahiDataTest(unittest.TestCase):
    def test_every_camera_has_a_stream_and_coordinate(self):
        cams = load(server.CIMAHI)
        self.assertEqual(len(cams), 17)
        for cam in cams:
            self.assertTrue(cam["id"].startswith("cimahi-"))
            self.assertIn("rtc/api/stream.m3u8?src=", cam["src"])
            self.assertEqual(cam["regionLabel"], "Cimahi")
            self.assertEqual(cam["corridor"], "cimahi")
            float(cam["lat"])
            float(cam["lng"])

    def test_merge_keeps_the_cimahi_source(self):
        cams = server.merged_cams(load(server.CACHE), load(server.ATCS),
                                  load(server.KBB), load(server.KAB), load(server.CIMAHI))
        cimahi = [cam for cam in cams
                  if any(s["source"] == "cimahi" for s in cam["streams"])]
        self.assertEqual(len(cimahi), 17)


class RegionsEndpointTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.httpd = ThreadingHTTPServer(("127.0.0.1", 0), server.Handler)
        cls.origin = "http://127.0.0.1:%d" % cls.httpd.server_address[1]
        cls.thread = threading.Thread(target=cls.httpd.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.httpd.shutdown()
        cls.httpd.server_close()

    def test_get_regions(self):
        with urllib.request.urlopen(self.origin + "/api/regions", timeout=10) as response:
            self.assertEqual(response.status, 200)
            self.assertIn("application/json", response.headers["Content-Type"])
            payload = json.load(response)
        self.assertEqual(len(payload["regions"]), 34)
        kinds = [r["kind"] for r in payload["regions"]]
        self.assertEqual(kinds.count("kecamatan"), 30)
        self.assertEqual(kinds.count("area"), 4)

    def test_payload_is_cached_in_memory(self):
        first = server.regions_payload()
        second = server.regions_payload()
        self.assertIs(first, second)


def proxied(url):
    return "/hls?u=" + urllib.parse.quote(url, safe="")


class FixUrlTest(unittest.TestCase):
    def test_repairs_truncated_scheme(self):
        self.assertEqual(server._fix_url("https:/pelindung.bandung.go.id:8443/a/b.m3u8"),
                         "https://pelindung.bandung.go.id:8443/a/b.m3u8")

    def test_trims_and_quotes_spaces(self):
        self.assertEqual(server._fix_url("  https://host/a b.m3u8?x=1&y=2  "),
                         "https://host/a%20b.m3u8?x=1&y=2")

    def test_keeps_url_punctuation(self):
        self.assertEqual(server._fix_url("https://host/a.m3u8?token=a%20b#frag"),
                         "https://host/a.m3u8?token=a%20b#frag")


class RewriteManifestTest(unittest.TestCase):
    BASE = "https://origin.example/live/"

    def test_segment_lines_point_at_the_proxy(self):
        text = "#EXTM3U\nseg1.ts\nhttps://cdn.example/abs.ts\n"
        out = server._rewrite_manifest(text, self.BASE).splitlines()
        self.assertEqual(out, ["#EXTM3U",
                               proxied("https://origin.example/live/seg1.ts"),
                               proxied("https://cdn.example/abs.ts")])

    def test_uri_attributes_are_rewritten(self):
        text = '#EXTM3U\n#EXT-X-MAP:URI="init.mp4"\nseg1.m4s\n'
        out = server._rewrite_manifest(text, self.BASE).splitlines()
        self.assertEqual(out[1], '#EXT-X-MAP:URI="'
                         + proxied("https://origin.example/live/init.mp4") + '"')

    def test_other_tags_stay_verbatim(self):
        text = "#EXTM3U\n#EXT-X-VERSION:3\n#EXT-X-TARGETDURATION:2\n"
        self.assertEqual(server._rewrite_manifest(text, self.BASE).splitlines(),
                         text.splitlines())

    def test_query_strings_are_encoded(self):
        out = server._rewrite_manifest("#EXTM3U\nseg.ts?token=a b\n", self.BASE).splitlines()
        self.assertEqual(out[1], proxied("https://origin.example/live/seg.ts?token=a b"))

    def test_blank_lines_are_kept(self):
        self.assertEqual(server._rewrite_manifest("#EXTM3U\n\n\nseg.ts\n", self.BASE),
                         "#EXTM3U\n\n\n" + proxied("https://origin.example/live/seg.ts"))


class BuildRegionsGeometryTest(unittest.TestCase):
    RING = [(0.0, 0.0), (10.0, 0.0), (10.0, 10.0), (0.0, 10.0), (0.0, 0.0)]
    HOLE = [(2.0, 2.0), (4.0, 2.0), (4.0, 4.0), (2.0, 4.0), (2.0, 2.0)]

    def test_in_ring_inside_and_outside(self):
        self.assertTrue(build_regions.in_ring(5.0, 5.0, self.RING))
        self.assertFalse(build_regions.in_ring(15.0, 5.0, self.RING))

    def test_inside_accepts_the_outer_ring(self):
        self.assertTrue(build_regions.inside([[self.RING]], 5.0, 5.0))

    def test_inside_rejects_points_in_a_hole(self):
        polygon = [self.RING, self.HOLE]
        self.assertFalse(build_regions.inside([polygon], 3.0, 3.0))
        self.assertTrue(build_regions.inside([polygon], 1.0, 1.0))

    def test_a_point_outside_every_polygon(self):
        self.assertFalse(build_regions.inside([[self.RING]], 50.0, 50.0))

    def test_polygons_of_handles_both_types(self):
        polygon = {"type": "Polygon", "coordinates": [self.RING]}
        self.assertEqual(build_regions.polygons_of(polygon), [[self.RING]])
        multi = {"type": "MultiPolygon", "coordinates": [[self.RING], [self.RING]]}
        self.assertEqual(len(build_regions.polygons_of(multi)), 2)


if __name__ == "__main__":
    unittest.main()
