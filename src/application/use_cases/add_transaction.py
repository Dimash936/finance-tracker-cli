"""Use Case add"""
from src.application.dto.transaction_dto import TransactionDTO
from src.domain.entity.transaction import Transaction
from src.domain.repository.transaction_repository import TransactionRepository


def add_transaction(repo: TransactionRepository, transaction: TransactionDTO) -> str:
    """Create and add a new transaction, return its ID"""
    tx = Transaction(
        id = "",
        amount = transaction.amount,
        type = transaction.type,
        date = transaction.date,
        note = transaction.note or "",
        categories=list(transaction.categories)
    )
    return repo.add(tx)
