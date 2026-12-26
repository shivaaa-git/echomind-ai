# EchoMind AI Setup Reference

Run the commands below from the repository root on macOS to install dependencies, run tests, and start the local server.

1. Initialize the Swift menu bar app and local SQLite database:
   ```bash
   ./scripts/install.sh
   ```
2. Run the automated test suite (uses an isolated temporary database):
   ```bash
   python3 -B tests/run_tests.py
   ```
3. Start the server and passive watcher (expects local `$ANTIGRAVITY_LS_ADDRESS` and `$ANTIGRAVITY_CSRF_TOKEN` environment variables):
   ```bash
   ./scripts/stop.sh || true
   ./scripts/start.sh --keep-awake
   ```
4. Check server status:
   ```bash
   curl -s http://127.0.0.1:8765/api/status
   ```
5. Open `http://127.0.0.1:8765` to configure contacts, display aliases, relationship notes, and WhatsApp (`.zip`/`.txt`) or Instagram (`.json`/`.html`) exports.
