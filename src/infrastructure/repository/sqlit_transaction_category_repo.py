"""Sqlite repository for edge between transaction and category"""
import sqlite3

from src.domain.repository.transaction_category_repository import (
    TransactionCategoryRepository,
)

_SCHEMA_TX_CATEGORIES = """
CREATE TABLE IF NOT EXISTS transaction_categories (
    tx_id TEXT NOT NULL,
    category_name TEXT NOT NULL,
    PRIMARY KEY (tx_id, category_name)
);
"""


class SQLiteTransactionCategoryRepository(TransactionCategoryRepository):
    """SQLite storage for transaction↔category links."""

    def __init__(self, conn: sqlite3.Connection) -> None:
        """Initalize"""
        self._conn = conn
        self._conn.execute(_SCHEMA_TX_CATEGORIES)
        self._conn.commit()

    def add_link(self, tx_id: str, category_name: str) -> bool:
        """add edge"""
        cur = self._conn.execute(
            "INSERT OR IGNORE INTO transaction_categories (tx_id, category_name) "
            "VALUES (?, ?)",
            (tx_id, category_name),
        )
        self._conn.commit()
        return cur.rowcount > 0

    def remove_links_by_transaction(self, tx_id: str) -> int:
        """Remove all edges with specified transaction."""
        cur = self._conn.execute(
            "DELETE FROM transaction_categories WHERE tx_id = ?",
            (tx_id,),
        )
        self._conn.commit()
        return cur.rowcount

    def remove_links_by_category(self, category_name: str) -> int:
        """Remove all edges with specified category."""
        cur = self._conn.execute(
            "DELETE FROM transaction_categories WHERE category_name = ?",
            (category_name,),
        )
        self._conn.commit()
        return cur.rowcount

    def get_categories_for_transactions(
        self, tx_ids: list[str]
    ) -> dict[str, list[str]]:
        """return dict where key is transaction id and value is list of categories"""
        ids = list(tx_ids)
        if not ids:
            return {}

        placeholders = ",".join(["?"] * len(ids))

        query = (
                "SELECT tx_id, category_name "
                "FROM transaction_categories "
                "WHERE tx_id IN (" + placeholders + ")"
        )

        rows = self._conn.execute(query, ids).fetchall()

        result: dict[str, list[str]] = {}
        for tx_id, cat in rows:
            if tx_id not in result:
                result[tx_id] = []
            result[tx_id].append(cat)
        return result