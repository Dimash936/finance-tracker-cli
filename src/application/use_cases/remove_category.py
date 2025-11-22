"""Remove category use case"""
from src.domain.repository.category_repository import CategoryRepository


def remove_category(repo: CategoryRepository, category_name: str) -> bool:
    """Remove category from the repository."""
    return repo.remove(category_name)
