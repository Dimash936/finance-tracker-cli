"""Category repository"""

from abc import ABC, abstractmethod

from src.domain.entity.category import Category


class CategoryRepository(ABC):
    """Abstract class of category repository"""

    @abstractmethod
    def add(self, name: str) -> bool:
        """Add category to the repository"""
        pass

    @abstractmethod
    def remove(self, name: str) -> bool:
        """Remove category from the repository"""
        pass

    @abstractmethod
    def list_all(self) -> list[Category]:
        """list all categories"""
        pass
