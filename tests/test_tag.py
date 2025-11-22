import sqlite3
from datetime import date
from pathlib import Path

import pytest

from src.application.use_cases.add_category import add_category
from src.application.use_cases.tag_transaction_category import tag_transaction_with_category
from src.domain.entity.category import Category
from src.infrastructure.repository.sqlite_category_repo import SQLiteCategoryRepository
from src.infrastructure.repository.sqlite_transaction_repo import SQLiteTransactionRepository
from src.infrastructure.repository.sqlit_transaction_category_repo import SQLiteTransactionCategoryRepository
from src.application.dto.transaction_dto import TransactionDTO
from src.application.use_cases.add_transaction import add_transaction


def test_tag_repository_transaction(tmp_path):
    db_file = tmp_path / "test_tag.db"
    conn = sqlite3.connect(db_file)
    repoTransaction = SQLiteTransactionRepository(db_file)
    repoCategory = SQLiteCategoryRepository(conn)
    repoEdge = SQLiteTransactionCategoryRepository(conn)

    transaction = TransactionDTO(type="income", amount=1000.5, date=date(2025, 1, 1), note="note")
    category = Category(name="food")
    tx_id = add_transaction(repoTransaction, transaction)
    add_category(repoCategory, category.name)
    assert tag_transaction_with_category(repoEdge, repoCategory, repoTransaction,
                                  tx_id, category.name) == True

    with pytest.raises(ValueError):
        tag_transaction_with_category(repoEdge, repoCategory, repoTransaction,
                                             "bad_id", category.name)

        tag_transaction_with_category(repoEdge, repoCategory, repoTransaction,
                                             tx_id, "bad_name")

    assert repoEdge.get_categories_for_transactions([tx_id]) == {tx_id : [category.name]}
