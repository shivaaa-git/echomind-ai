# EchoMind AI Troubleshooting Guide

### 1. Dashboard shows "Offline Fallback"
EchoMind reads `ANTIGRAVITY_LS_ADDRESS` and `ANTIGRAVITY_CSRF_TOKEN` from the active session environment.
If you restarted your Mac:
```bash
./scripts/stop.sh && ./scripts/start.sh --keep-awake
```
Then reload `http://127.0.0.1:8765`.

### 2. Import reports "0 messages matched your name"
Your WhatsApp or Instagram archive may use your full name, phone label, or nickname.
Check **Senders found in export** below the import control, enter that exact string in **Your Name in This Chat Export**, and import again (duplicate messages are skipped cleanly).

### 3. macOS Privacy / Full Disk Access / Gatekeeper Warnings
macOS restricts access to `~/Library/Group Containers/group.net.whatsapp.WhatsApp.shared/ChatStorage.sqlite` and quarantines downloaded `.zip` archives:
1. **Grant Full Disk Access (for live WhatsApp reading):**
   - Open `System Settings -> Privacy & Security -> Full Disk Access` (`open "x-apple.systempreferences:com.apple.preference.security?Privacy_AllFiles"`).
   - Enable **Terminal** / **iTerm** (or whichever terminal/host runs `./scripts/start.sh`).
   - Restart EchoMind: `./scripts/stop.sh && ./scripts/start.sh --keep-awake`.
2. **Downloaded as a ZIP (Gatekeeper quarantine):**
   ```bash
   xattr -dr com.apple.quarantine .
   ./scripts/install.sh
   ```
3. **Workaround without Full Disk Access:**
   - Export any chat from WhatsApp (`Export Chat -> Without Media`) and upload the `.zip` or `.txt` file under **Import Chats** to use style calibration and Quick Reply (`Option + Shift + Space`).
4. **Windows / Linux:** Live `ChatStorage.sqlite` monitoring targets macOS WhatsApp Desktop only; use chat exports elsewhere.
5. Verify your contact's **Display Name** matches their WhatsApp Desktop chat title.

### 4. Port 8765 Already in Use
```bash
lsof -i :8765
kill -9 <PID>
./scripts/start.sh --keep-awake
```

### 5. Reset Local Database
```bash
./scripts/stop.sh
rm -f "$HOME/Library/Application Support/EchoMindAI/echomind.db"
./scripts/install.sh
```
