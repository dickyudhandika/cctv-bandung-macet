# Liveness probe
> `[LIVE]` means a real segment came back, not that the API listed the camera.

*Rev 2026-11-30. Plan: none — shipped before the structure landed. Tasks: BACKEND8, BACKEND16 (2026-12-11).*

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

`check_live(cams, max_age)` sweeps in two phases. First `sweep_hosts` groups every camera by `host:port` and probes up to two stream URLs per host (`probe_host`: 3 s timeout each; a second URL rescues a host whose first camera is dead). Any HTTP answer — a 404 or a 403 included — proves the host is up; only a network failure (timeout, stalled TLS handshake, refused connection, DNS) marks it down, and that host's streams are never fetched. Second, the remaining cameras go through `check_one` in a `ThreadPoolExecutor(max_workers=20)`. The per-source map is cached with a timestamp. A camera is `live` if any of its sources is live; each `streams` entry gets its own `live` flag and a `status` of `live`, `offline` or `unknown`.

A host that fails the pre-flight reports `status: "unknown"` on every stream it holds. That is the difference between "this camera is off" and "the server holding this camera is not answering": on 2026-12-11 `pelindung.bandung.go.id:3443` accepted TCP and never completed TLS, which stalled a sweep over 432 cameras for over half an hour; with the pre-flight the same cold sweep finishes in about 50 s and every one of those 432 streams is `unknown`, not `offline`.

The sweep is single-flight: `check_live` holds `_sweep_lock` while probing, so a second request that arrives mid-sweep waits for it and returns its result instead of starting another 20-thread pool. Normal reads reuse the cache for 300 s; `?recheck=1` sets `max_age=0`, which is what the `⟳` button calls.

Every sweep re-probes every host, so a recovered host comes back on the next sweep (at most 300 s later) or immediately on `⟳`.

Failures are swallowed: a timeout, a TLS error, a 403, and a truncated manifest all mean "not live" and produce no log line.

## 3. Surfaces

| Surface | Lane | Notes |
|---|---|---|
| `/api/cams` — merges `live` and `status` into each camera and each `streams` entry | BACKEND | `?recheck=1` forces a fresh probe. `status` is `live`, `offline` or `unknown`; `live` stays `status == "live"`. |
| `⟳` button — refetches with `recheck=1` | UI | Disables itself and shows `…` while probing. |
| Liveness word, tile state, map marker and readout | UI | Three states, read from `status`: `[LIVE]`; `[OFFLINE]` with a dashed frame, hidden by `live only`; `[UNREACHABLE]` for `unknown`, with a solid `border-strong` frame and `source unreachable`, kept by `live only`. Markers and the map readout use the same three words (`UI15`). See [`../camera-wall/feature.md`](../camera-wall/feature.md). |

## 4. Decisions

- **Segment HEAD, not manifest alone.** A stale manifest can point at deleted segments; the segment check is what separates a listed camera from a working one.
- **Two source kinds, two probes.** Pelindung serves TS; ATCS serves fMP4 behind a master playlist. The probe follows the master and uses GET for fMP4 because mediamtx rejects HEAD, but keeps HEAD for the TS feeds.
- **Any source live.** A matched camera stays on the wall if either Pelindung or ATCS answers; the per-source `live` flags let the player choose.
- **4 KB floor.** Some cameras answer 200 with an empty or error body. A real 14s TS segment, or a 2s fMP4 segment, is tens of kilobytes.
- **20 workers.** The origin is a small government host. Twenty concurrent probes finish the set without looking like an attack, even with the ATCS extras.
- **Five-minute cache.** Cameras drop and return on the order of minutes; probing on every page turn would be wasteful.
- **Silent failure.** A per-camera error log would be noise; the wall already shows the result.
- **A host is the unit of failure.** 432 of 525 cameras sit on one `host:port`, so one probe answers for all of them; probing them one by one is 432 timeouts for one fact.
- **Any HTTP answer proves the host is up.** The pre-flight asks whether the server answers at all, not whether a camera works; a 404 or 403 on the probed stream is the camera's problem and is left to `check_stream`.
- **Unknown is not offline.** Calling a dead host's cameras offline would hide 432 tiles behind the default `live only` toggle and tell the visitor those cameras are switched off, when the city's video server is the thing that is down.
- **Single-flight.** Two tabs, a reload mid-sweep, and the refresh button each used to start their own 20-thread pool; the sweep lock makes the later request wait and reuse the first result.

## 5. Config and ops

The 12s timeout, 4 KB floor, 20 workers, and 300s TTL are constants inline in `server.py` (`check_stream`, `check_live`, and the `/api/cams` handler). The host pre-flight adds `HOST_PROBE_TIMEOUT = 3` and `HOST_PROBE_URLS = 2` and probes hosts with a `min(8, hosts)` pool, so a sweep that meets a dead host pays at most ~6 s for it. Raising the worker count is an owner decision per `AGENTS.md`.

Measured 2026-12-11 with `pelindung.bandung.go.id:3443` down: 50 s cold (`GET /api/cams`), 19 ms warm, 525 cameras reported as 59 `live`, 41 `offline`, 425 `unknown`.

## 6. Attachments

None.
