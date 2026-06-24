"""
SQLite database layer for the Positivus API (Project 3).

This module owns the connection to the single-file SQLite database
(``positivus.db``) and creates the tables the app needs on startup.

Why SQLite?
    * Built into Python (the ``sqlite3`` module) — nothing to install.
    * The whole database is one file, created next to this file.
    * Portable SQL if you ever upgrade to PostgreSQL/MySQL later.

Where the database file lives is chosen SAFELY at startup:
    1. If the DB_PATH environment variable is set AND that location is writable
       (e.g. "/data/positivus.db" on a Hugging Face Space with *paid* persistent
       storage enabled), it is used.
    2. Otherwise it falls back to "positivus.db" next to this file
       (works locally and on the Hugging Face FREE tier).
    3. As a last resort it uses the system temp folder.

This means the app will NEVER crash just because a configured path (like
"/data" on the free tier) is not writable — it quietly falls back instead.
"""

import os
import sqlite3
import tempfile


def _is_writable_dir(path: str) -> bool:
    """Return True if we can create ``path`` and write a file inside it."""
    try:
        os.makedirs(path, exist_ok=True)
        test_file = os.path.join(path, ".write_test")
        with open(test_file, "w") as f:
            f.write("ok")
        os.remove(test_file)
        return True
    except Exception:
        return False


def _resolve_db_file() -> str:
    """Pick the first writable location for the database file.

    Order of preference: DB_PATH env var -> next to this module -> temp dir.
    """
    candidates = []

    env_path = os.environ.get("DB_PATH")
    if env_path:
        candidates.append(env_path)

    # Local / free-tier default: right next to this module.
    candidates.append(os.path.join(os.path.dirname(__file__), "positivus.db"))

    # Absolute last resort: a guaranteed-writable temp folder.
    candidates.append(os.path.join(tempfile.gettempdir(), "positivus.db"))

    for candidate in candidates:
        db_dir = os.path.dirname(candidate) or "."
        if _is_writable_dir(db_dir):
            return candidate

    # Should never get here, but return the temp path just in case.
    return candidates[-1]


# Resolved once when the app starts.
DB_FILE = _resolve_db_file()
print(f"[database] Using SQLite file: {DB_FILE}")


def get_conn() -> sqlite3.Connection:
    """Open a new SQLite connection.

    ``row_factory = sqlite3.Row`` makes rows behave like dictionaries, so we
    can do ``row["email"]`` and easily convert a row to a plain ``dict``.
    """
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    return conn


def init_db() -> None:
    """Create the ``contacts`` and ``subscribers`` tables if they don't exist.

    Safe to call every time the app starts — ``CREATE TABLE IF NOT EXISTS``
    does nothing when the tables are already there.
    """
    conn = get_conn()
    conn.executescript(
        """
        CREATE TABLE IF NOT EXISTS contacts (
            id           INTEGER PRIMARY KEY AUTOINCREMENT,
            name         TEXT,
            email        TEXT NOT NULL,
            message      TEXT,
            contact_type TEXT DEFAULT 'sayHi',
            created_at   TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS subscribers (
            id         INTEGER PRIMARY KEY AUTOINCREMENT,
            email      TEXT NOT NULL UNIQUE,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
        """
    )
    conn.commit()
    conn.close()
