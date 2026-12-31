#!/usr/bin/env python3
"""
EchoMind AI Master Test Suite Runner
Uses an isolated temporary database so real local data is never touched.
"""
import os
import sys
import shutil
import tempfile
import unittest
from pathlib import Path

TEMP_DIR = tempfile.mkdtemp(prefix="echomind_test_")
os.environ["ECHOMIND_DB_PATH"] = str(Path(TEMP_DIR) / "test_echomind.db")

sys.path.insert(0, str(Path(__file__).parent.parent))


def main():
    print("Running EchoMind AI test suite (isolated temp DB)...")

    try:
        loader = unittest.TestLoader()
        suite = loader.discover(start_dir=str(Path(__file__).parent), pattern="test_*.py")

        runner = unittest.TextTestRunner(verbosity=2)
        result = runner.run(suite)

        if result.wasSuccessful():
            print(f"All {result.testsRun} tests passed.")
            sys.exit(0)
        else:
            print(f"{len(result.failures)} failures, {len(result.errors)} errors.")
            sys.exit(1)
    finally:
        shutil.rmtree(TEMP_DIR, ignore_errors=True)


if __name__ == "__main__":
    main()
