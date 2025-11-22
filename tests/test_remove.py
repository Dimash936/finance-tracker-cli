from datetime import date
from src.application.dto.transaction_dto import TransactionDTO
from src.application.use_cases.add_transaction import add_transaction
from src.application.use_cases.remove_transaction import remove_transaction
from src.application.use_cases.list_all_transactions import list_all_transactions
from src.infrastructure.repository.sqlite_transaction_repo import SQLiteTransactionRepository


def test_remove_sqlite(tmp_path):
    db = tmp_path / "test_finance.db"

    repo = SQLiteTransactionRepository(str(db))

    # add two items
    id1 = add_transaction(repo, TransactionDTO("income", 100, date(2025, 1, 1), "a"))
    id2 = add_transaction(repo, TransactionDTO("expense", 50, date(2025, 1, 2), "b"))

    # remove first
    assert remove_transaction(repo, id1) is True

    # reopen the DB to ensure persistence
    repo2 = SQLiteTransactionRepository(str(db))
    txs = list(list_all_transactions(repo2))
    assert len(txs) == 1
    assert txs[0].id == id2

    # remove non-existing
    assert remove_transaction(repo2, "zzz") is False