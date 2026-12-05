# SETUP — who runs each role

Every person runs this project with different tools. This file records which coding agent and which model run each role in **this** repo. It is the only place a model or agent is named; every other doc says "the UI role" or "the BACKEND role" and reads the details from here.

**Confirmed by:** Dicky, 2026-12-02

Rule 0 in [`AGENTS.md`](AGENTS.md) runs the setup interview with the `grilling` skill (install it locally first — Rule 6) whenever a cell below still holds an unfilled `FILL:` marker, the person at the keyboard is not the one in **Confirmed by**, or the work needs a role that is not listed here.

## Required roles

| Role | Job | Agent | Model ID | Effort | Switch command |
|---|---|---|---|---|---|
| **UI** | Frontier model. What a user sees and touches: `index.html`, the grid, the controls, the tile states. | Claude Code | `claude-opus-5-5` | high | `claude --model claude-opus-5-5`, then `/effort high` |
| **BACKEND** | Cheap model. Data, infrastructure, scripts, config. | opencode (Ollama Cloud) | `ollama-cloud/deepseek-v4.1-flash:1017` | max | `opencode -m ollama-cloud/deepseek-v4.1-flash:1017`, variant `max` |

Re-recorded 2026-11-30 by the owner: UI moves to Claude Code on Opus 5.5 (high effort); BACKEND stays on opencode with DeepSeek V4.1 Flash 1017 via Ollama Cloud, at max effort. Keep the lanes separate.

What each role owns, file by file, is the **Lanes** table in [`AGENTS.md`](AGENTS.md).

## Review roles

Used by Rule 9 in [`AGENTS.md`](AGENTS.md). They own no files and have no task rows.

| Role | Job | Agent | Model ID | Effort | Switch command |
|---|---|---|---|---|---|
| **REVIEW** | A fresh check of a finished code task. Reads, runs checks, returns a verdict; edits nothing. | Claude Code | `claude-sonnet-5-5` | high | `/model claude-sonnet-5-5` |
| **BACKUP** | Stands in for REVIEW only when REVIEW can't be reached. Same brief; edits nothing. REVIEW rechecks its pass later. | opencode | `ollama-cloud/glm-5.3` | max | `opencode -m ollama-cloud/glm-5.3` |
| **ESCALATE** | One fix attempt after a second `block`. Where Opus already builds the lane, a fresh session at this effort. | Claude Code | `claude-opus-5-5` | xhigh | `/model claude-opus-5-5` |

## Extra roles

| Role | Owns | Must-use skill | Agent | Model ID | Effort | Switch command |
|---|---|---|---|---|---|---|
| **SCOUT** | Fallback source discovery when a normal stream search is blocked (403/404, DNS, WAF, no endpoint): find and verify public camera/stream endpoints, record evidence and terms. Evidence only; no repo edits, no code. | `—` | Hermes (CLI) | `ollama-cloud/deepseek-v4.1-flash:1017` | high | `hermes chat --provider ollama-cloud -m deepseek-v4.1-flash:1017 --reasoning high` |

SCOUT is a fallback, not a first search: hand it a blocked host or a page with no obvious endpoint. It returns a report; BACKEND still writes the adapter and data files. The switch command was tested 2026-12-02 with a one-shot `OK`.

Any work that is not UI, BACKEND or OWNER needs its own role here **before** any agent does it. There is no fallback: a caption is not BACKEND work just because BACKEND is free. Example of a filled row:

| Role | Owns | Must-use skill | Agent | Model ID | Effort | Switch command |
|---|---|---|---|---|---|---|
| **CAPTION** | Captions, cover lines, posts, on-screen words | `<copy-skill>` | opencode | `ollama-cloud/minimax-m3` | — | `opencode -m ollama-cloud/minimax-m3` |

A role name is one uppercase word. Its tasks are numbered like any lane (`CAPTION1`, `CAPTION2`, …), and Rule 1 checks the running agent and model against its row.
