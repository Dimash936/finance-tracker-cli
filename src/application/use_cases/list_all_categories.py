"""List category use case"""
from src.domain.entity.category import Category
from src.domain.repository.category_repository import CategoryRepository


def list_category(repo: CategoryRepository) -> list[Category]:
    """List all categories."""
    return repo.list_all()
