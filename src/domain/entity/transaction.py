"""Transaction entity with read only business logic."""

from dataclasses import dataclass, field
from datetime import date

VALID_TYPES = {"income", "expense"}

@dataclass
class Transaction:
    """Transaction entity with minimal information needed."""
    id: str
    amount: float
    type: str
    date: date
    note: str = ""
    categories: list[str] = field(default_factory=list)
    def __post_init__(self) -> None:
        """Check for invariants"""
        if self.type not in VALID_TYPES:
            raise ValueError(f"Invalid transaction type: {self.type}")
        if self.amount <= 0:
            raise ValueError(f"Invalid transaction amount: {self.amount}")
