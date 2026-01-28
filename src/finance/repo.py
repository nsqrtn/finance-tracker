"""Repository layer for database operations."""
import sqlite3
from datetime import date
from pathlib import Path

from finance.domain import Category, Transaction

DB_NAME = "finance.db"


def get_connection(db_path: Path | None = None) -> sqlite3.Connection:
    """Get database connection."""
    path = db_path if db_path else Path(DB_NAME)
    return sqlite3.connect(path)


def init_db(db_path: Path | None = None) -> None:
    """Initialize database tables."""
    with get_connection(db_path) as conn:
        conn.execute("CREATE TABLE IF NOT EXISTS categories (name TEXT PRIMARY KEY)")
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS transactions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                amount REAL, description TEXT, category TEXT, date TEXT, type TEXT,
                FOREIGN KEY(category) REFERENCES categories(name)
            )
            """
        )


def add_category(cat: Category, db_path: Path | None = None) -> None:
    """Add a new category."""
    with get_connection(db_path) as conn:
        conn.execute("INSERT INTO categories (name) VALUES (?)", (cat.name,))


def list_categories(db_path: Path | None = None) -> list[Category]:
    """List all categories."""
    with get_connection(db_path) as conn:
        cur = conn.execute("SELECT name FROM categories")
        return [Category(name=row[0]) for row in cur.fetchall()]


def delete_category(name: str, db_path: Path | None = None) -> None:
    """Delete a category."""
    with get_connection(db_path) as conn:
        conn.execute("DELETE FROM categories WHERE name = ?", (name,))


def add_transaction(t: Transaction, db_path: Path | None = None) -> None:
    """Add a new transaction."""
    with get_connection(db_path) as conn:
        conn.execute(
            "INSERT INTO transactions (amount, description, category, date, type) "
            "VALUES (?, ?, ?, ?, ?)",
            (t.amount, t.description, t.category, t.date.isoformat(), t.type),
        )


def delete_transaction(t_id: int, db_path: Path | None = None) -> None:
    """Delete a transaction by ID."""
    with get_connection(db_path) as conn:
        conn.execute("DELETE FROM transactions WHERE id = ?", (t_id,))


def list_transactions(
    category: str | None = None,
    type_: str | None = None,
    after: date | None = None,
    before: date | None = None,
    db_path: Path | None = None,
) -> list[Transaction]:
    """List transactions with filters."""
    query = "SELECT id, amount, description, category, date, type FROM transactions WHERE 1=1"
    params = []
    if category:
        query += " AND category = ?"
        params.append(category)
    if type_:
        query += " AND type = ?"
        params.append(type_)
    if after:
        query += " AND date >= ?"
        params.append(after.isoformat())
    if before:
        query += " AND date <= ?"
        params.append(before.isoformat())

    with get_connection(db_path) as conn:
        cur = conn.execute(query, params)
        return [
            Transaction(
                id=r[0],
                amount=r[1],
                description=r[2],
                category=r[3],
                date=date.fromisoformat(r[4]),
                type=r[5],
            )
            for r in cur.fetchall()
        ]