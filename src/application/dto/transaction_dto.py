""""""
from dataclasses import dataclass, field
from datetime import date


@dataclass
class TransactionDTO:
    """Dto class for Transaction"""
    type: str
    amount: float
    date: date
    note: str = ""
    categories: list[str] = field(default_factory=list)