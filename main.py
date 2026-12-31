#!/usr/bin/env python3
"""
EchoMind AI — Entrypoint
Initializes clean local database, launches passive WhatsApp watcher, and runs web dashboard.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from app.core.database import init_db
from app.core.whatsapp_watcher import whatsapp_watcher
from app.ui.server import run_server


def main():
    print("EchoMind AI starting on http://127.0.0.1:8765 (read-only watcher, no auto-send)")

    init_db()
    whatsapp_watcher.start()
    run_server()


if __name__ == "__main__":
    main()
