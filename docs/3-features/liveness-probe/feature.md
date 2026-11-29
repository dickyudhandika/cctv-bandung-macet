# Liveness probe
> A green dot means a real segment came back, not that the API listed the camera.

*Rev 2026-11-30. Plan: none — shipped before the structure landed. Tasks: —.*

**Status:** done

---

## 1. What it is

The city API lists 436 cameras and its own header claims they are online. In practice about two thirds serve video. The probe establishes which ones actually do before the wall paints a green dot.

## 2. How it works

`check_one(cam)`:

1. Fetch the manifest with a 12s timeout and read at most 16 KB.
2. Reject anything that does not start with `#EXTM3U`.
3. Take the last non-comment line — the newest segment — and resolve it against the manifest's directory when it is relative.
4. `HEAD` that segment, again 12s. Live means `Content-Length > 4096`.

`check_live(cams, max_age)` runs `check_one` over every camera in a `ThreadPoolExecutor(max_workers=20)` and caches the result map with a timestamp. Normal reads reuse it for 300s; `?recheck=1` sets `max_age=0`, which is what the `⟳` button calls.

Failures are swallowed: a timeout, a TLS error, a 403, and a truncated manifest all mean "not live" and produce no log line.

## 3. Surfaces

| Surface | Lane | Notes |
|---|---|---|
| `/api/cams` — merges `live` into each camera object | BACKEND | `?recheck=1` forces a fresh probe. |
| `⟳` button — refetches with `recheck=1` | UI | Disables itself and shows `…` while probing. |
| Liveness dot and `offline` tile state | UI | Green pulse vs grey, no tooltip. |

## 4. Decisions

- **Segment HEAD, not manifest alone.** A stale manifest can point at deleted segments; the HEAD is what separates a listed camera from a working one.
- **4 KB floor.** Some cameras answer 200 with an empty or error body. A real 14s segment is tens of kilobytes.
- **20 workers.** The origin is a small government host. Twenty concurrent probes finish the set in about half a minute without looking like an attack.
- **Five-minute cache.** Cameras drop and return on the order of minutes; probing on every page turn would be wasteful.
- **Silent failure.** A per-camera error log would be noise; the wall already shows the result.

## 5. Config and ops

The 12s timeout, 4 KB floor, 20 workers, and 300s TTL are constants inline in `server.py` (`check_one`, `check_live`, and the `/api/cams` handler). Raising the worker count is an owner decision per `AGENTS.md`.

## 6. Attachments

None.
