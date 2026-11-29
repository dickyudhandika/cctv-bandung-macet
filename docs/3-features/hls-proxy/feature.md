# HLS proxy
> The reason the wall can play at all: manifests and segments re-served from localhost.

*Rev 2026-11-30. Plan: none — shipped before the structure landed. Tasks: —.*

**Status:** done

---

## 1. What it is

`GET /hls?u=<upstream-url>` fetches one upstream resource and returns it as if it came from the local server. For a manifest it rewrites every child URL so the player keeps coming back to localhost. Without it, hls.js cannot read a single byte: the stream host sends `Access-Control-Allow-Origin: https://pelindung.bandung.go.id` and nothing else.

## 2. How it works

- The `u` parameter must start with `http://` or `https://`; anything else is a 400.
- Upstream is fetched with the browser-ish `User-Agent` from `UA`, a 20s timeout, and an unverified TLS context (`CERT_NONE`, `check_hostname=False`).
- If the target ends in `.m3u8` or the body begins with `#EXTM3U`, the text is decoded, every non-comment line is resolved against the manifest's directory and rewritten to `/hls?u=<fully-quoted absolute url>`, and the response is `application/vnd.apple.mpegurl`. Comment lines, including `#EXT-X-KEY` and `#EXT-X-MAP`, pass through untouched.
- Anything else (`.ts` segments) is passed through byte-for-byte with the upstream `Content-Type`.
- Every response carries `Access-Control-Allow-Origin: *` and `Cache-Control: no-store`.
- The handler speaks HTTP/1.1 and skips the body for `HEAD`, so the liveness probe can reuse it.

## 3. Surfaces

| Surface | Lane | Notes |
|---|---|---|
| `/hls` | BACKEND | Open fetch proxy, bound to `127.0.0.1` only. |
| Player `src` per live tile | UI | `'/hls?u=' + encodeURIComponent(cam.stream_cctv)`. |

## 4. Decisions

- **Rewrite, don't redirect.** A 302 to the upstream segment would hit CORS in the player; the manifest has to come back pointing at localhost.
- **No cache.** Segments are live; caching them would show stale video and grow disk use. `no-store` also keeps hls.js from serving a fragment twice.
- **Accept any http(s) target.** The proxy is a localhost-only convenience, not a router; adding an allowlist would break stream hosts that move between CDNs. It does mean the process must never be exposed beyond loopback — see [`../../0-strategy.md`](../../0-strategy.md) risks and `BACKEND3`.
- **Unverified TLS.** Kept because the origin chain did not verify here; `BACKEND3` is the task to revisit it.

## 5. Config and ops

The bind address is hard-coded to `127.0.0.1` in `main()`; the port comes from `argv[1]` (default 8765). No environment variables.

## 6. Attachments

None.
