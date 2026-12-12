"""Connection policy shared by writers, live readers, and snapshot ingestion."""

from contextlib import contextmanager
import os
from pathlib import Path
import sqlite3
from threading import Event


def is_busy(error):
    code = getattr(error, "sqlite_errorcode", None)
    if code is not None:
        return code & 255 in {sqlite3.SQLITE_BUSY, sqlite3.SQLITE_LOCKED}
    return any(word in str(error).lower() for word in ("locked", "busy"))


def retry(operation, *args, attempts=4, on_busy=None, **kwargs):
    for attempt in range(attempts):
        try:
            return operation(*args, **kwargs)
        except sqlite3.OperationalError as error:
            if not is_busy(error) or attempt == attempts - 1:
                raise
            if on_busy is not None:
                on_busy()
            Event().wait((25 << attempt) / 1000)


class Connection(sqlite3.Connection):
    def execute(self, sql, parameters=()):
        return retry(super().execute, sql, parameters)

    def commit(self):
        return retry(super().commit)

    def __exit__(self, kind, value, traceback):
        if kind is None:
            try:
                self.commit()
            except BaseException:
                self.rollback()
                raise
        else:
            self.rollback()


def connect(path, *, mode=None, immutable=False, query_only=False):
    timeout = int(os.environ.get("ARITHMETIC_SQLITE_BUSY_TIMEOUT_MS", "15000"))
    if not 0 <= timeout <= 60_000:
        raise ValueError("ARITHMETIC_SQLITE_BUSY_TIMEOUT_MS must be between 0 and 60000")
    name = str(path)
    if mode:
        name = Path(path).resolve().as_uri() + f"?mode={mode}"
        if immutable:
            name += "&immutable=1"
    db = sqlite3.connect(name, uri=bool(mode), factory=Connection)
    try:
        db.execute(f"PRAGMA busy_timeout = {timeout}")
        if mode == "ro" or query_only:
            db.execute("PRAGMA query_only = ON")
    except BaseException:
        db.close()
        raise
    return db


@contextmanager
def snapshot(db):
    if db.in_transaction:
        yield
    else:
        db.execute("BEGIN DEFERRED")
        try:
            yield
        finally:
            db.rollback()


def checkpoint(db, *, wait=False):
    """Return SQLite's busy/frame receipt. A live reader can pin the WAL."""
    if db.execute("PRAGMA journal_mode").fetchone()[0] == "wal":
        previous = db.execute("PRAGMA busy_timeout").fetchone()[0]
        if not wait:
            db.execute("PRAGMA busy_timeout = 0")
        try:
            return tuple(db.execute("PRAGMA wal_checkpoint(TRUNCATE)").fetchone())
        finally:
            if not wait:
                db.execute(f"PRAGMA busy_timeout = {previous}")
    return None
