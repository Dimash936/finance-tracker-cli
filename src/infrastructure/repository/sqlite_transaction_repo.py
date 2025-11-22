"""sql transaction"""
import sqlite3
import uuid
from datetime import date

from src.domain.entity.transaction import Transaction
from src.domain.repository.transaction_repository import TransactionRepository

_SCHEMA = """
CREATE TABLE IF NOT EXISTS transactions (
    id TEXT PRIMARY KEY,
    type TEXT NOT NULL,
    amount REAL NOT NULL,
    date TEXT NOT NULL,  -- ISO 'YYYY-MM-DD'
    note TEXT NOT NULL
);
"""


class SQLiteTransactionRepository(TransactionRepository):
    """SQLite-backed repository with on-disk persistence."""

    def __init__(self, db_path: str = "finance.db") -> None:
        """Initalize repository."""
        self._conn = sqlite3.connect(db_path)
        self._conn.execute(_SCHEMA)
        self._conn.commit()

    def add(self, transaction: Transaction) -> str:
        """Insert transaction into DB and return its ID."""
        new_id = uuid.uuid4().hex
        transaction.id = new_id
        self._conn.execute(
            "INSERT INTO transactions (id, type, amount, date, note) VALUES (?, ?, ?, ?, ?)",
            (new_id, transaction.type, float(transaction.amount)
                 , transaction.date.isoformat(), transaction.note),
        )
        self._conn.commit()
        return new_id

    def list_all(self) -> list[Transaction]:
        """Return all transactions from DB."""
        rows = self._conn.execute(
            "SELECT id, type, amount, date, note FROM transactions ORDER BY date DESC, id DESC"
        ).fetchall()

        items: list[Transaction] = []
        for _id, _type, amount, d_str, note in rows:
            items.append(
                Transaction(
                    id=_id,
                    type=_type,
                    amount=float(amount),
                    date=date.fromisoformat(d_str),
                    note=note or "",
                )
            )
        return items

    def remove(self, id: str) -> bool:
        """Remove transaction from repository by id."""
        cur = self._conn.execute(
            "DELETE FROM transactions WHERE id = ?",
            (id,)
        )
        self._conn.commit()
        return cur.rowcount > 0
