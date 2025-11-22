"""Add category use case"""
from src.domain.repository.category_repository import CategoryRepository


def add_category(repo: CategoryRepository, category_name: str) -> bool:
    """Add category to the repository."""
    return repo.add(category_name)
