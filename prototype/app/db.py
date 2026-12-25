"""SQLite storage for results."""
import json
import sqlite3
import uuid
from contextlib import closing
from datetime import datetime, timezone

from . import config

SCHEMA = """CREATE TABLE IF NOT EXISTS results (
    id TEXT PRIMARY KEY, created_at TEXT NOT NULL, filename TEXT NOT NULL,
    label TEXT, score REAL NOT NULL, frames_sampled INTEGER NOT NULL,
    frame_scores TEXT NOT NULL, timings TEXT NOT NULL)"""


def _connect():
    conn = sqlite3.connect(config.DB_PATH)
    conn.row_factory = sqlite3.Row
    return closing(conn)


def init() -> None:
    config.UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
    with _connect() as conn, conn:
        conn.execute(SCHEMA)


def save(filename: str, det) -> str:
    result_id = uuid.uuid4().hex
    with _connect() as conn, conn:
        conn.execute(
            "INSERT INTO results VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
            (result_id, datetime.now(timezone.utc).isoformat(timespec="seconds"), filename, det.label,
             det.score, det.frames_sampled, json.dumps(det.frame_scores), json.dumps(det.timings)),
        )
    return result_id


def get(result_id: str) -> dict | None:
    with _connect() as conn:
        row = conn.execute("SELECT * FROM results WHERE id = ?", (result_id,)).fetchone()
    if row is None:
        return None
    result = dict(row)
    result["frame_scores"] = json.loads(result["frame_scores"])
    result["timings"] = json.loads(result["timings"])
    return result
