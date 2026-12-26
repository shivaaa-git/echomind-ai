# EchoMind AI: User Guide

Local-first macOS messaging copilot for drafting WhatsApp and Instagram replies without auto-sending.

EchoMind builds a per-contact style and memory index from your exported chat archives, reads macOS WhatsApp Desktop storage in read-only mode for allowlisted contacts, copies generated reply drafts onto the clipboard, and leaves sending manually to you (`Cmd + V` then `Return`).

## Quick Setup (macOS)

### Prerequisites
1. macOS (Apple Silicon or Intel) with Python 3.9+
2. Local model bridge credentials (`ANTIGRAVITY_LS_ADDRESS`, `ANTIGRAVITY_CSRF_TOKEN`)
3. WhatsApp Desktop for Mac (optional, only required for live passive drafting; Instagram and Quick Reply work without it)

### Install & Start

```bash
./scripts/install.sh
./scripts/start.sh --keep-awake
```

- `./scripts/install.sh` compiles the Swift `EchoMindMenu` status bar binary and initializes the local SQLite database.
- `./scripts/start.sh --keep-awake` starts the background watcher and local HTTP server at `http://127.0.0.1:8765`.

### Dashboard Configuration (`http://127.0.0.1:8765`)
1. Open **Contacts & Setup** to set your display name aliases and add allowlisted contacts (or pick chat names from WhatsApp Desktop).
2. Add factual context notes under **Memories** for each contact if needed.
3. Open **Import Chats** and upload a WhatsApp export (`.zip` or `_chat.txt`) or Instagram export (`.json` / `.html`).

## How Drafting Works

- **WhatsApp Desktop (Passive Watcher):**
  - Reads `ChatStorage.sqlite` with `?mode=ro` (no Meta API requests or browser automation).
  - Debounces incoming bursts for ~2s, generates short separate bubbles, saves them to Draft Inbox, and stages one bubble at a time on your clipboard (`pbcopy`) with a macOS notification.
- **Instagram DMs (Quick Reply):**
  - Import your Instagram `message_1.json` or `.html` export so replies match your conversation history.
  - Copy any incoming message, trigger Quick Reply (`Option + Shift + Space` or web UI), and paste the staged draft yourself.

## Privacy & Safety Controls

- **No Auto-Send:** `FailSafeController` blocks automated Return/send events at code level.
- **Allowlist Only:** Only contacts explicitly enabled by you are monitored.
- **Delete Per Contact:** Selecting **Forget** permanently deletes all local messages, memories, style notes, and drafts for that contact.

## Management Commands

- Install: `./scripts/install.sh`
- Start: `./scripts/start.sh --keep-awake`
- Status: `./scripts/status.sh`
- Stop: `./scripts/stop.sh`
- Tests: `python3 -B tests/run_tests.py`
