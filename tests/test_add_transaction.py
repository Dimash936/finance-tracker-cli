from datetime import date
import pytest

from src.application.dto.transaction_dto import TransactionDTO
from src.application.use_cases.add_transaction import add_transaction
from src.infrastructure.repository.in_memory_transaction_repo import InMemoryTransactionRepository
from src.infrastructure.repository.sqlite_transaction_repo import SQLiteTransactionRepository


def test_add_happy_path(tmp_path):
    db_file = tmp_path / "test.db"
    repo = SQLiteTransactionRepository(db_file)
    dto = TransactionDTO(type="income", amount=1000.5, date=date(2025, 1, 1), note="note")
    new_id = add_transaction(repo, dto)
    assert isinstance(new_id, str) and len(new_id) > 0


@pytest.mark.parametrize("bad_type", ["", "INC", "spend", "Income", "EXPENSE"])
def test_invalid_type_raises(bad_type, tmp_path):
    db_file = tmp_path / "test.db"
    repo = SQLiteTransactionRepository(db_file)
    dto = TransactionDTO(type=bad_type, amount=10.0, date=date(2025, 1, 1))
    with pytest.raises(ValueError):
        add_transaction(repo, dto)


@pytest.mark.parametrize("bad_amount", [0.0, -1.0])
def test_non_positive_amount_raises(bad_amount, tmp_path):
    db_file = tmp_path / "test.db"
    repo = SQLiteTransactionRepository(db_file)
    dto = TransactionDTO(type="expense", amount=bad_amount, date=date(2025, 1, 1))
    with pytest.raises(ValueError):
        add_transaction(repo, dto)