"""Standalone SQLite store; every write is committed or rolled back atomically."""
import sqlite3
from contextlib import contextmanager
from filelock import FileLock


@contextmanager
def exclusive_store(root):
    root.mkdir(parents=True, exist_ok=True)
    with FileLock(root / 'server.lock', timeout=0):
        yield


@contextmanager
def connection(app, *, write=False):
    conn = sqlite3.connect(app.state.db_path, timeout=10, isolation_level=None)
    conn.row_factory = sqlite3.Row
    try:
        conn.execute('PRAGMA foreign_keys = ON')
        conn.execute('BEGIN IMMEDIATE' if write else 'BEGIN')
        yield conn
        conn.commit()
    except BaseException:
        conn.rollback()
        raise
    finally:
        conn.close()


def initialize(app):
    with sqlite3.connect(app.state.db_path) as conn:
        conn.execute('PRAGMA journal_mode = WAL')
        conn.execute("""CREATE TABLE IF NOT EXISTS noesis_campaigns (
            id TEXT PRIMARY KEY, faction_id TEXT NOT NULL, course_title TEXT NOT NULL,
            state_json TEXT NOT NULL,
            created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
            updated_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now'))
        )""")
