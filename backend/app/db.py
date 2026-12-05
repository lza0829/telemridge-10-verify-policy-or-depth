from __future__ import annotations
import sqlite3
from contextlib import contextmanager
from pathlib import Path
from app.config import DB_PATH


def connect() -> sqlite3.Connection:
    Path(DB_PATH).parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys=ON")
    return conn


@contextmanager
def db():
    conn = connect()
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def init_schema(conn: sqlite3.Connection) -> None:
    conn.executescript(
        """
        CREATE TABLE IF NOT EXISTS devices(
          id INTEGER PRIMARY KEY,
          name TEXT NOT NULL UNIQUE,
          online TEXT NOT NULL DEFAULT '是',
          last_seen TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS policy(
          id INTEGER PRIMARY KEY CHECK(id=1),
          buffer_cap INTEGER NOT NULL,
          soft_water INTEGER NOT NULL,
          hard_water INTEGER NOT NULL,
          truth_source TEXT NOT NULL DEFAULT '水位实测',
          backpressure TEXT NOT NULL,
          downsample_n INTEGER NOT NULL,
          replay_window_sec INTEGER NOT NULL,
          frozen TEXT NOT NULL DEFAULT '否'
        );
        CREATE TABLE IF NOT EXISTS buffer_rows(
          id INTEGER PRIMARY KEY AUTOINCREMENT,
          device_id INTEGER NOT NULL,
          seq INTEGER NOT NULL,
          payload TEXT NOT NULL,
          status TEXT NOT NULL,
          at TEXT NOT NULL,
          UNIQUE(device_id, seq)
        );
        CREATE TABLE IF NOT EXISTS disconnects(
          device_id INTEGER PRIMARY KEY,
          since TEXT,
          pending INTEGER NOT NULL DEFAULT 0
        );
        CREATE TABLE IF NOT EXISTS acks(
          id INTEGER PRIMARY KEY AUTOINCREMENT,
          device_id INTEGER NOT NULL,
          seq INTEGER NOT NULL,
          cloud_ref TEXT NOT NULL,
          at TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS half_ingest(
          id INTEGER PRIMARY KEY AUTOINCREMENT,
          device_id INTEGER NOT NULL,
          payload TEXT NOT NULL,
          status TEXT NOT NULL,
          at TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS events(
          id INTEGER PRIMARY KEY AUTOINCREMENT,
          device_id INTEGER,
          kind TEXT NOT NULL,
          detail TEXT NOT NULL,
          at TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS verify_proj(
          id INTEGER PRIMARY KEY AUTOINCREMENT,
          kind TEXT NOT NULL,
          projection TEXT NOT NULL,
          proj_verdict TEXT,
          proj_block INTEGER NOT NULL DEFAULT 0,
          at TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS proj_call(
          id INTEGER PRIMARY KEY CHECK(id=1),
          verdict TEXT,
          pinned TEXT NOT NULL DEFAULT '否',
          at TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS truth_verdicts(
          id INTEGER PRIMARY KEY AUTOINCREMENT,
          device_id INTEGER NOT NULL,
          seq INTEGER NOT NULL,
          payload TEXT NOT NULL,
          truth_source TEXT NOT NULL,
          proj_conclusion TEXT NOT NULL,
          proj_block INTEGER NOT NULL,
          measured_conclusion TEXT NOT NULL,
          measured_block INTEGER NOT NULL,
          conflict INTEGER NOT NULL,
          chosen TEXT NOT NULL,
          ok INTEGER NOT NULL,
          status TEXT NOT NULL,
          depth_before INTEGER NOT NULL,
          depth_after INTEGER NOT NULL,
          at TEXT NOT NULL
        );
        """
    )
    migrate_policy_columns(conn)
    migrate_verify_columns(conn)


def _columns(conn: sqlite3.Connection, table: str) -> set[str]:
    return {r["name"] for r in conn.execute(f"PRAGMA table_info({table})").fetchall()}


def migrate_policy_columns(conn: sqlite3.Connection) -> None:
    """Add columns introduced after the initial snapshot to an existing policy row."""
    cols = _columns(conn, "policy")
    if "truth_source" not in cols:
        conn.execute(
            "ALTER TABLE policy ADD COLUMN truth_source TEXT NOT NULL DEFAULT '水位实测'"
        )


def migrate_verify_columns(conn: sqlite3.Connection) -> None:
    """Structured verdict columns on the projection ledger for older DBs."""
    cols = _columns(conn, "verify_proj")
    if "proj_verdict" not in cols:
        conn.execute("ALTER TABLE verify_proj ADD COLUMN proj_verdict TEXT")
    if "proj_block" not in cols:
        conn.execute(
            "ALTER TABLE verify_proj ADD COLUMN proj_block INTEGER NOT NULL DEFAULT 0"
        )
