# I06 — A dead host should not take the wall down

- **Status:** `[ ]` raw
- **Captured:** 2026-12-11
- **From:** owner
- **Said:** "can u reconnect to all host now." … "what do you prefer 1 or 2?" … "go"
- **One sentence:** When one upstream host stops answering TLS, `/api/cams` spends the whole probe budget timing out 432 cameras on it and the wall never renders.

## Problem

On 2026-12-11 the Pelindung video host (`pelindung.bandung.go.id:3443`) accepted TCP and then never answered the TLS handshake. Every one of its 432 cameras then burned several 12–20 s fetches inside `check_stream`, 20 at a time. `GET /api/cams` did not answer after 90 s, and the wall (`index.html:470`, no abort) waits forever. The city's camera API on `:8443` answered in 0.06 s throughout, so the cameras were listed and reachable in principle; only the video endpoint was dead.

The existing probe has no notion of a host. It cannot tell "this camera is offline" from "the server that holds 432 cameras is not answering", so it pays the full timeout 432 times and then reports all 432 as offline.

## Idea as told

Owner asked which fix was preferred, then said go. Directions floated:

1. **Host-aware circuit breaker** — one cheap probe per host per sweep; a host that fails it is skipped and its cameras reported `unknown`, retried every five minutes. Plus single-flight so concurrent requests share one sweep instead of each starting a 20-thread pool.
2. **Shorter per-stream timeout** — 20 s down to ~4 s. Still ~7 minutes cold, and it trades real detection of slow-but-working streams for speed.

The owner chose 1.

## Why it might matter

- **The wall loads in seconds while an upstream is broken**, instead of never.
- **The result stops lying.** `live: false` today means "offline" (`index.html:689`, `:696`, `:701`) and the default `live only` toggle hides the tile; a dead host would silently delete 432 cameras from the wall. `unknown` keeps them visible with the truth.
- **The host is a shared dependency.** 432 of 525 cameras sit on one host, so a per-host failure is the common case, not an edge case.

## Open questions

- **Does the city count probes as load?** The breaker reduces requests, so this is safe either way.
- **How fast must a broken host recover?** Retry every 300 s matches the existing liveness cache; the `⟳` button re-probes immediately.

## Triage

- **Verdict:** build
- **Why:** owner said go; `docs/0-strategy.md` has no **Now** line, so triage is build/park/drop and the owner chose build.
- **Plan doc:** none — split straight to tasks at the owner's request (Rule 3 exception, logged).
- **Task IDs:** BACKEND16, UI15
- **Decided on:** 2026-12-11
