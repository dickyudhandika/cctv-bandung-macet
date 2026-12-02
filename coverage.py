#!/usr/bin/env python3
"""Print camera and live counts for every corridor on the wall.

A wall corridor with zero cameras or zero live cameras is a failure:
that is the check the plan uses to decide the coverage work is done.
Cibiru/Cileunyi is not a corridor on the wall, so it is not printed.

Run: python3 coverage.py
"""
import sys

import server


def main():
    cams = server.merged_cams(server.load_cams(), server.load_atcs(),
                              server.load_kbb(), server.load_kab(), server.load_cimahi())
    live = server.check_live(cams)
    corridors = server.load_corridors()
    rows = []
    failed = []
    for corridor in corridors:
        ids = corridor.get("cameras", [])
        n = len(ids)
        n_live = sum(1 for cid in ids if (live.get(cid) or {}).get("live"))
        rows.append((corridor["id"], corridor["name"], n, n_live))
        if n == 0 or n_live == 0:
            failed.append(corridor["id"])
    width = max(len(row[0]) for row in rows) if rows else 10
    print(f"{'corridor':{width}}  cameras  live")
    for cid, _name, n, n_live in rows:
        print(f"{cid:{width}}  {n:>7}  {n_live:>4}")
    if failed:
        print("FAIL: no cameras or no live cameras in " + ", ".join(failed))
        return 1
    print(f"OK: {len(rows)} corridors have at least one live camera")
    return 0


if __name__ == "__main__":
    sys.exit(main())
