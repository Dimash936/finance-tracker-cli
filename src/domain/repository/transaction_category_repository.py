"""Edge between transaction and category repo"""
from abc import ABC, abstractmethod


class TransactionCategoryRepository(ABC):
    """Links between transactions and categories."""

    @abstractmethod
    def add_link(self, tx_id: str, category_name: str) -> bool:
        """Create link tx↔category. Return True if created, False if already existed."""
        pass

    @abstractmethod
    def remove_links_by_transaction(self, tx_id: str) -> int:
        """Remove all links for given transaction. Return number of rows removed."""
        pass

    @abstractmethod
    def remove_links_by_category(self, category_name: str) -> int:
        """Remove all links for given category. Return number of rows removed."""
        pass

    @abstractmethod
    def get_categories_for_transactions(
        self, tx_ids: list[str]
    ) -> dict[str, list[str]]:
        """Return mapping tx_id -> list of categories for given transactions."""
        pass