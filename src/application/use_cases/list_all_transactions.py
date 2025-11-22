"""Use case list all transactions"""
from src.domain.entity.transaction import Transaction
from src.domain.repository.transaction_repository import TransactionRepository


def list_all_transactions(repo: TransactionRepository) -> list[Transaction]:
    """Return all transactions from repository."""
    return repo.list_all()