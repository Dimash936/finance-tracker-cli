"""Sql category repository"""
import sqlite3

from src.domain.entity.category import Category
from src.domain.repository.category_repository import CategoryRepository

_SCHEMA = """
CREATE TABLE IF NOT EXISTS categories (
    name TEXT PRIMARY KEY
);
"""


class SQLiteCategoryRepository(CategoryRepository):
    """SQLite-backed category storage."""

    def __init__(self, conn: sqlite3.Connection) -> None:
        """Init repository."""
        self._conn = conn
        self._conn.execute(_SCHEMA)
        self._conn.commit()

    def add(self, name: str) -> bool:
        """Add a category to the repository."""
        cur = self._conn.execute(
            "INSERT OR IGNORE INTO categories (name) VALUES (?)",
            (name,),
        )
        self._conn.commit()
        return cur.rowcount > 0

    def remove(self, name: str) -> bool:
        """Delete a category from the repository."""
        cur = self._conn.execute(
            "DELETE FROM categories WHERE name = ?",
            (name,),
        )
        self._conn.commit()
        return cur.rowcount > 0

    def list_all(self) -> list[Category]:
        """Return all categories."""
        rows = self._conn.execute(
            "SELECT name FROM categories ORDER BY name"
        ).fetchall()
        items: list[Category] = [Category(name=row[0]) for row in rows]
        return items
