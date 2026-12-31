# EchoMind AI

Local-first macOS messaging copilot for drafting WhatsApp and Instagram replies without auto-sending.

EchoMind watches local WhatsApp Desktop storage in read-only mode, pulls context from imported chat history stored in SQLite FTS5, and stages reply drafts onto the macOS clipboard one message at a time. No local model weights are loaded on disk and no UI automation clicks Send.

## Key Capabilities

- **Local-First Draft Generation:** Reads `ChatStorage.sqlite` with `?mode=ro`, debounces incoming message bursts (2s), and queues clipboard drafts for allowlisted contacts. Draft generation uses a local Antigravity Language Server HTTP bridge (`ANTIGRAVITY_LS_ADDRESS` / `ANTIGRAVITY_CSRF_TOKEN`) when running inside Antigravity and falls back to offline rule-based drafts otherwise.
- **Instagram Archive Import:** Parses exported Instagram `.json` / `.html` archives (fixing Meta UTF-8 mojibake) for style calibration and quick replies via the web UI or `Option + Shift + Space`.
- **Sequential Clipboard Queue:** Stages multi-line replies one bubble at a time (`1/N`, `2/N`) and advances after `Cmd + V` and `Enter` (~40ms WAL check or `Option + N` hotkey).
- **Native macOS Menu Bar App:** Swift Cocoa/Carbon menu bar binary (`EchoMindMenu`) showing allowlisted contacts and queue state.
- **Safety Controls:** `FailSafeController` blocks programmatic Enter/send actions in code, alongside one-click emergency stop and full per-contact SQLite cascade deletion.

## Architecture

```mermaid
flowchart LR
    WA["WhatsApp Desktop (ChatStorage.sqlite read-only)"] -->|Allowlist watch| W["Burst Debouncer & Context Puller"]
    EXP["Chat Archives (.zip / .txt / .json / .html)"] -->|Importer & UTF-8 fix| DB["SQLite + FTS5 (echomind.db)"]
    W --> RG["Reply Generator"]
    DB -->|Memories & Examples| RG
    RG <-->|HTTP+JSON| AI["Gemini Flash Bridge"]
    RG --> SAFE["FailSafeController (No Auto-Send)"]
    SAFE -->|pbcopy & notification| CLIP["macOS Clipboard"]
    SAFE --> UI["Web UI & Menu Bar"]
```

## Quick Start (macOS)

### Prerequisites
- macOS (Apple Silicon or Intel) with Python 3.9+
- WhatsApp Desktop for Mac (optional, only required for live passive watching)

### Install & Run

```bash
git clone https://github.com/shivaaa-git/echomind-ai.git
cd echomind-ai
./scripts/install.sh
./scripts/start.sh --keep-awake
```

Open `http://127.0.0.1:8765` to set your chat aliases, allowlisted contacts, relationship notes, and chat exports.

## Project Structure

```text
echomind-ai/
├── main.py                      # Entrypoint (DB init, passive watcher, HTTP server)
├── AGENT_SETUP.md               # Automated setup reference
├── app/
│   ├── core/
│   │   ├── config.py            # Portable paths & security flags
│   │   ├── database.py          # SQLite schema, FTS5 search & cascade wipe
│   │   ├── intelligence.py      # Model HTTP+JSON bridge
│   │   ├── importer.py          # WhatsApp TXT/ZIP & Instagram JSON/HTML parsers
│   │   ├── style_engine.py      # Style calibration stats & prompt tuning
│   │   ├── memory.py            # Relationship notes, FTS5 & approved examples
│   │   ├── reply_generator.py   # Multi-bubble reply draft engine
│   │   ├── whatsapp_watcher.py  # Read-only WhatsApp Desktop burst watcher
│   │   ├── security.py          # Zero-auto-send enforcement & input sanitizer
│   │   └── reports.py           # Daily communication summaries
│   └── ui/
│       ├── server.py            # Threaded stdlib HTTP server & REST API (:8765)
│       ├── static/              # Web Dashboard (HTML/CSS/JS)
│       └── menubar/             # Native macOS Swift status bar app
├── scripts/                     # install.sh, start.sh, stop.sh, status.sh, uninstall.sh
├── docs/                        # Setup & troubleshooting docs
└── tests/                       # Isolated temp-DB test suite
```

## Management & Testing

| Action | Command |
| :--- | :--- |
| Start copilot (keep Mac awake) | `./scripts/start.sh --keep-awake` |
| Check status | `./scripts/status.sh` |
| Stop server and menu bar | `./scripts/stop.sh` |
| Run test suite | `python3 -B tests/run_tests.py` |
| Remove local app data | `./scripts/uninstall.sh` |

See [docs/README.md](docs/README.md) and [docs/TROUBLESHOOTING.md](docs/TROUBLESHOOTING.md) for troubleshooting notes.

## Privacy & License

- Zero third-party Python dependencies (Python stdlib + native macOS Cocoa).
- Local chat archives and drafts stay in `~/Library/Application Support/EchoMindAI/echomind.db` (gitignored).
- Distributed under the [MIT License](LICENSE).
