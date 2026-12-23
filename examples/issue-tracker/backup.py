"""Consistent SQLite backup via the backup API. Usage: backup.py SOURCE.db DEST.db"""
import sqlite3
import sys
from pathlib import Path

source, dest = map(Path, sys.argv[1:3])
if not source.is_file():
    sys.exit(f"no database at {source}")
if dest.exists():
    sys.exit(f"refusing to overwrite {dest}")
src, dst = sqlite3.connect(source), sqlite3.connect(dest)
src.backup(dst)
result = dst.execute("PRAGMA integrity_check").fetchone()[0]
rows = dst.execute("SELECT count(*) FROM issues").fetchone()[0]
src.close()
dst.close()
print(f"backup {result}, {rows} issues")
sys.exit(0 if result == "ok" else 1)
