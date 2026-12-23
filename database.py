
import sqlite3
from pathlib import Path
from contextlib import closing

# Database file location
DB_PATH = Path(__file__).resolve().parent / "requests.db"


def init_db():
    """Create the requests table if it does not exist."""

    with closing(sqlite3.connect(DB_PATH)) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS requests (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL,
                request_type TEXT NOT NULL,
                message TEXT NOT NULL,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
        """)
        conn.commit()


def add_request(name, email, request_type, message):
    """Save a new request in the database."""

    with closing(sqlite3.connect(DB_PATH)) as conn:
        conn.execute("""
            INSERT INTO requests
            (name, email, request_type, message)
            VALUES (?, ?, ?, ?)
        """, (name, email, request_type, message))
        conn.commit()


def get_requests():
    """Return all requests, newest first."""

    with closing(sqlite3.connect(DB_PATH)) as conn:
        conn.row_factory = sqlite3.Row

        requests = conn.execute("""
            SELECT * FROM requests
            ORDER BY created_at DESC, id DESC
        """).fetchall()

        return requests
