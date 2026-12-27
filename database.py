"""Make the database in memory, from the files in the folder data/."""
import sqlite3
from pathlib import Path

DATA = Path(__file__).resolve().parent / "data"


def run_file(db, name):
    file = DATA / name
    if file.exists():
        db.executescript(file.read_text(encoding="utf-8"))


def open_database(with_rows=True):
    """Every start is a fresh start, so nothing you try can harm the lists."""
    db = sqlite3.connect(":memory:")
    for name in ("tables.sql", "tables_part_3.sql"):
        run_file(db, name)
    for name in ("tuesday.sql", "wednesday.sql"):
        if with_rows:
            run_file(db, name)
    return db
