"""SQLite helpers for the tarih-sitesi application."""

from contextlib import contextmanager
import os
from pathlib import Path
import sqlite3
from typing import Iterator


DEFAULT_DB_PATH = "data/tarih.db"
SCHEMA_PATH = Path(__file__).with_name("schema.sql")


def get_db_path() -> str:
    """Return the configured database path or the project default."""
    return os.environ.get("DB_PATH") or DEFAULT_DB_PATH


@contextmanager
def get_db() -> Iterator[sqlite3.Connection]:
    """Yield a database connection and always close it after use."""
    db_path = get_db_path()
    if db_path != ":memory:" and not db_path.startswith("file:"):
        Path(db_path).parent.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(db_path, uri=db_path.startswith("file:"))
    connection.row_factory = sqlite3.Row
    try:
        yield connection
        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()


def init_db() -> None:
    """Create the database schema using the configured database path."""
    schema = SCHEMA_PATH.read_text(encoding="utf-8")
    with get_db() as connection:
        connection.executescript(schema)
