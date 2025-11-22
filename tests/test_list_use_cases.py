import pytest
from datetime import date

from src.application.dto.transaction_dto import TransactionDTO
from src.application.use_cases.add_transaction import add_transaction
from src.application.use_cases.list_all_transactions import list_all_transactions
from src.infrastructure.repository.in_memory_transaction_repo import InMemoryTransactionRepository
from src.infrastructure.repository.sqlite_transaction_repo import SQLiteTransactionRepository


def test_add_and_list_transactions_in_memory(tmp_path):
    db_file = tmp_path / "test.db"
    repo = SQLiteTransactionRepository(db_file)

    # add two transactions
    id1 = add_transaction(
        repo,
        TransactionDTO(type="income", amount=100.5, date=date(2025, 1, 1), note="salary"),
    )
    id2 = add_transaction(
        repo,
        TransactionDTO(type="expense", amount=50.0, date=date(2025, 1, 2), note="food"),
    )

    assert id1 != id2

    txs = list_all_transactions(repo)
    print(txs)
    assert len(txs) == 2

    ids = {tx.id for tx in txs}
    notes = {tx.note for tx in txs}

    assert id1 in ids and id2 in ids
    assert notes == {"salary", "food"}