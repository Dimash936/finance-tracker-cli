"""Remove use case"""
from src.domain.repository.transaction_repository import TransactionRepository


def remove_transaction(repo: TransactionRepository, id: str) -> bool:
    """Remove transaction from repository."""
    return repo.remove(id)