"""In memory transaction"""
import uuid

from src.domain.entity.transaction import Transaction
from src.domain.repository.transaction_repository import TransactionRepository

TYPES = ['income', 'expense']
class InMemoryTransactionRepository(TransactionRepository):
    """Simple in-memory transaction repository (for tests/dev)."""
    def __init__(self) -> None:
        """Init"""
        self._transactions: dict[str, Transaction] = {}

    def add(self, transaction: Transaction) -> str:
        """Store the transaction and return a generated ID."""
        new_id = uuid.uuid4().hex
        transaction.id = new_id
        self._transactions[new_id] = transaction
        return new_id

    def list_all(self) -> list[Transaction]:
        """Return a list of all transactions."""
        return list(self._transactions.values())

    def remove(self, id: str) -> bool:
        """Remove transaction from repository."""
        is_valid = id in self._transactions
        del self._transactions[id]
        return is_valid
