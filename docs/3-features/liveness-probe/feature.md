# Liveness probe
> `[LIVE]` means a real segment came back, not that the API listed the camera.

*Rev 2026-11-30. Plan: none — shipped before the structure landed. Tasks: BACKEND8.*

**Status:** done

---

## 1. What it is

The city API lists 436 cameras and its own header claims they are online. ATCS adds 29 sources (11 alternate streams and 18 new angles), ATCS KBB adds 42 Lembang/Padalarang cameras, Dishub Kab. Bandung adds 12, and Cimahi Smart City adds 17, for 525 cameras after dedupe. In practice a varying share serves video. The probe establishes which ones actually do before the wall marks a tile `[LIVE]`.

## 2. How it works

`check_one(cam)` probes every entry in `cam["streams"]` (one for most cameras, two for the 11 Pelindung/ATCS matches) and returns `{live, sources}`:

1. Fetch the manifest with a 12s timeout and read at most 16 KB.
2. Reject anything that does not start with `#EXTM3U`.
3. If it is a master playlist (`#EXT-X-STREAM-INF`), take the first variant line, resolve it, and fetch that media playlist.
4. If the media playlist has `#EXT-X-MAP` (fMP4), `GET` the init segment and require bytes, then `GET` the newest segment and require more than 4 KB. mediamtx answers `HEAD` with 404, so fMP4 must use GET.
5. Otherwise (the TS feeds), `HEAD` the last segment and require `Content-Length > 4096`. If the origin sends no `Content-Length` (KBB, Kab. Bandung and Cimahi), fall back to a bounded `GET` and require more than 4 KB.

`check_live(cams, max_age)` runs `check_one` over every camera in a `ThreadPoolExecutor(max_workers=20)` and caches the per-source result map with a timestamp. A camera is `live` if any of its sources is live; each `streams` entry gets its own `live` flag. Normal reads reuse the cache for 300s; `?recheck=1` sets `max_age=0`, which is what the `⟳` button calls.

Failures are swallowed: a timeout, a TLS error, a 403, and a truncated manifest all mean "not live" and produce no log line.

## 3. Surfaces

| Surface | Lane | Notes |
|---|---|---|
| `/api/cams` — merges `live` into each camera and each `streams` entry | BACKEND | `?recheck=1` forces a fresh probe. |
| `⟳` button — refetches with `recheck=1` | UI | Disables itself and shows `…` while probing. |
| Liveness word and `offline` tile state | UI | `[LIVE]` vs `[OFFLINE]` with a dashed frame, no tooltip. |

## 4. Decisions

- **Segment HEAD, not manifest alone.** A stale manifest can point at deleted segments; the segment check is what separates a listed camera from a working one.
- **Two source kinds, two probes.** Pelindung serves TS; ATCS serves fMP4 behind a master playlist. The probe follows the master and uses GET for fMP4 because mediamtx rejects HEAD, but keeps HEAD for the TS feeds.
- **Any source live.** A matched camera stays on the wall if either Pelindung or ATCS answers; the per-source `live` flags let the player choose.
- **4 KB floor.** Some cameras answer 200 with an empty or error body. A real 14s TS segment, or a 2s fMP4 segment, is tens of kilobytes.
- **20 workers.** The origin is a small government host. Twenty concurrent probes finish the set without looking like an attack, even with the ATCS extras.
- **Five-minute cache.** Cameras drop and return on the order of minutes; probing on every page turn would be wasteful.
- **Silent failure.** A per-camera error log would be noise; the wall already shows the result.

## 5. Config and ops

The 12s timeout, 4 KB floor, 20 workers, and 300s TTL are constants inline in `server.py` (`check_stream`, `check_live`, and the `/api/cams` handler). Raising the worker count is an owner decision per `AGENTS.md`.

## 6. Attachments

None.
