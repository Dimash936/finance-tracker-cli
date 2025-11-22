import sqlite3
from pathlib import Path

from src.infrastructure.repository.sqlite_category_repo import SQLiteCategoryRepository
from src.domain.entity.category import Category


def test_sqlite_category_add_list_remove(tmp_path):
    db_file = tmp_path / "test_categories.db"
    conn = sqlite3.connect(db_file)
    repo = SQLiteCategoryRepository(conn)

    assert repo.add("food") is True

    cats = list(repo.list_all())
    assert len(cats) == 1
    assert cats[0].name == "food"

    assert repo.add("food") is False
    cats = list(repo.list_all())
    assert len(cats) == 1
    assert cats[0].name == "food"

    assert repo.add("salary") is True
    cats = list(repo.list_all())
    names = {c.name for c in cats}
    assert names == {"food", "salary"}

    assert repo.remove("food") is True
    cats = list(repo.list_all())
    names = {c.name for c in cats}
    assert names == {"salary"}

    assert repo.remove("non-existing") is False
    cats = list(repo.list_all())
    names = {c.name for c in cats}
    assert names == {"salary"}