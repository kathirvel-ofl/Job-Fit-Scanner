import sqlite3
from contextlib import closing
from datetime import datetime


class ScanHistory:
    """Saves every scan in a SQLite database and reads them back."""

    def __init__(self, db_path):
        self.db_path = str(db_path)
        self._create_table()

    def _connect(self):
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row  # rows behave like dictionaries
        return conn

    def _create_table(self):
        with closing(self._connect()) as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS scans (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    created_at TEXT NOT NULL,
                    job_title TEXT NOT NULL,
                    percent INTEGER NOT NULL,
                    label TEXT NOT NULL,
                    matched TEXT NOT NULL,
                    missing TEXT NOT NULL
                )
                """
            )
            conn.commit()

    def save(self, job_title, result):
        """Store one scan result (the dictionary from FitScorer.score)."""
        with closing(self._connect()) as conn:
            conn.execute(
                "INSERT INTO scans (created_at, job_title, percent, label, matched, missing) "
                "VALUES (?, ?, ?, ?, ?, ?)",
                (
                    datetime.now().strftime("%Y-%m-%d %H:%M"),
                    job_title or "Untitled",
                    result["percent"],
                    result["label"],
                    ", ".join(result["matched"]),
                    ", ".join(result["missing"]),
                ),
            )
            conn.commit()

    def all(self):
        """Return all saved scans, newest first."""
        with closing(self._connect()) as conn:
            rows = conn.execute("SELECT * FROM scans ORDER BY id DESC").fetchall()
        return [dict(row) for row in rows]