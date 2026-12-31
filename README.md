# EchoMind AI

macOS background helper and local web dashboard (`127.0.0.1:8765`) for drafting WhatsApp and Instagram replies onto the clipboard without auto-sending.

Implemented with Python standard library modules (`sqlite3`, `http.server`, `urllib.request`, `subprocess`) plus a small Swift Cocoa menu bar agent (`EchoMindMenu`). No local LLM weights or third-party Python packages are required.

## How It Works

1. **Read-Only WhatsApp Watcher (`app/core/whatsapp_watcher.py`):** Opens `~/Library/Group Containers/group.net.whatsapp.WhatsApp.shared/ChatStorage.sqlite` using `?mode=ro`, filters to allowlisted contacts, and debounces burst messages (~2s) before generating a draft.
2. **Archive Importer & Search (`app/core/importer.py`, `app/core/memory.py`):** Parses WhatsApp `.txt`/`.zip` exports and Instagram `.json`/`.html` exports (fixing Meta latin1-UTF8 mojibake) into a local SQLite + FTS5 database at `~/Library/Application Support/EchoMindAI/echomind.db`.
3. **Drafting & Fallback (`app/core/intelligence.py`, `app/core/reply_generator.py`):** Calls a local Antigravity Language Server HTTP+JSON endpoint (`ANTIGRAVITY_LS_ADDRESS` / `ANTIGRAVITY_CSRF_TOKEN`) when running inside Antigravity, and falls back to offline rule-based drafting otherwise.
4. **Manual Send Boundary (`app/core/security.py`):** Stages multi-line drafts onto the clipboard (`pbcopy`) one bubble at a time (`1/N` ... `N/N`). Programmatic Return/send actions are explicitly blocked in `FailSafeController`; you review, paste (`Cmd+V`), and press Enter yourself.

## Running on macOS

Requires macOS (Apple Silicon or Intel), Python 3.9+, Swift CLI tools (`swiftc` for the menu bar binary), and Full Disk Access for your terminal if reading live WhatsApp `ChatStorage.sqlite` (optional — Quick Reply and archive import work without it).

```bash
git clone https://github.com/shivaaa-git/echomind-ai.git
cd echomind-ai
./scripts/install.sh
./scripts/start.sh --keep-awake
```

Service controls: `./scripts/status.sh`, `./scripts/stop.sh`, and `./scripts/uninstall.sh`. More setup and macOS Gatekeeper notes live in [docs/TROUBLESHOOTING.md](docs/TROUBLESHOOTING.md).

## Running Tests

The unit suite sets `ECHOMIND_DB_PATH` to a temporary directory and mocks `pbcopy`:

```bash
python3 -B tests/run_tests.py
```

## License

MIT License. See [LICENSE](LICENSE).
