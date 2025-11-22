"""Transaction repository"""
from abc import ABC, abstractmethod

from src.domain.entity.transaction import Transaction


class TransactionRepository(ABC):
    """Abstract class for transaction repository"""
    @abstractmethod
    def add(self, transaction: Transaction) -> str:
        """Add transaction to repository and get its id"""
        pass
    @abstractmethod
    def list_all(self) -> list[Transaction]:
        """Return a list of all transactions."""
        pass

    @abstractmethod
    def remove(self, id: str) -> bool:
        """Remove transaction from repository."""
        pass