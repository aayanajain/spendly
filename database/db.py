import sqlite3
from contextlib import closing
from datetime import date
from pathlib import Path

from werkzeug.security import generate_password_hash


DB_PATH = Path(__file__).resolve().parents[1] / "expense_tracker.db"


def get_db() -> sqlite3.Connection:
    """Open a configured connection. The caller must close it."""
    db = sqlite3.connect(DB_PATH)
    db.row_factory = sqlite3.Row
    db.execute("PRAGMA foreign_keys = ON")
    return db


def init_db() -> None:
    with closing(get_db()) as db, db:
        db.execute("BEGIN")
        db.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL,
                created_at TEXT DEFAULT (datetime('now'))
            )
        """)
        db.execute("""
            CREATE TABLE IF NOT EXISTS expenses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL REFERENCES users(id),
                amount REAL NOT NULL,
                category TEXT NOT NULL,
                date TEXT NOT NULL,
                description TEXT,
                created_at TEXT DEFAULT (datetime('now'))
            )
        """)


def seed_db() -> None:
    """Insert development data only when there are no users."""
    with closing(get_db()) as db, db:
        # Serialize the empty-table check and inserts across startup processes.
        db.execute("BEGIN IMMEDIATE")
        if db.execute("SELECT 1 FROM users LIMIT 1").fetchone():
            return

        user = db.execute(
            "INSERT INTO users (name, email, password_hash) VALUES (?, ?, ?)",
            ("Demo User", "demo@spendly.com", generate_password_hash("demo123")),
        )
        today = date.today()
        expenses = [
            (350.00, "Food", 2, "Groceries"),
            (120.00, "Transport", 5, "Metro recharge"),
            (1500.00, "Bills", 8, "Electricity bill"),
            (450.00, "Health", 11, "Pharmacy"),
            (300.00, "Entertainment", 14, "Movie tickets"),
            (1200.00, "Shopping", 18, "Clothing"),
            (200.00, "Other", 22, "Miscellaneous"),
            (500.00, "Food", 26, "Dinner"),
        ]
        db.executemany(
            """
            INSERT INTO expenses (user_id, amount, category, date, description)
            VALUES (?, ?, ?, ?, ?)
            """,
            [
                (user.lastrowid, amount, category, today.replace(day=day).isoformat(), description)
                for amount, category, day, description in expenses
            ],
        )
