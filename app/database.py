"""SQLite connection handling and table creation."""
import os
import sqlite3
from contextlib import contextmanager
from pathlib import Path

# Database file lives in the project root by default.
# Override with the TICKETS_DB environment variable (used by the tests).
DEFAULT_DB = Path(__file__).resolve().parent.parent / "tickets.db"


def get_db_path() -> str:
    return os.environ.get("TICKETS_DB", str(DEFAULT_DB))


@contextmanager
def get_connection():
    """Yield a connection that commits on success and rolls back on error."""
    conn = sqlite3.connect(get_db_path())
    conn.row_factory = sqlite3.Row
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def init_db() -> None:
    """Create the tickets table if it does not exist yet."""
    with get_connection() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS tickets (
                id            INTEGER PRIMARY KEY AUTOINCREMENT,
                ticket_id     TEXT UNIQUE,
                customer_name TEXT NOT NULL,
                email         TEXT NOT NULL,
                subject       TEXT NOT NULL,
                description   TEXT NOT NULL,
                priority      TEXT NOT NULL CHECK (priority IN ('Low','Medium','High')),
                status        TEXT NOT NULL CHECK (status IN ('Open','In Progress','Resolved')),
                created_at    TEXT NOT NULL
            )
            """
        )
