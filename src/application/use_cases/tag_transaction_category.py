"""tag transaction with category"""
from src.domain.repository.category_repository import CategoryRepository
from src.domain.repository.transaction_category_repository import (
    TransactionCategoryRepository,
)
from src.domain.repository.transaction_repository import TransactionRepository


def tag_transaction_with_category(
    repo: TransactionCategoryRepository,
    category_repo: CategoryRepository,
    tx_repo: TransactionRepository,
    tx_id: str,
    category_name: str,
) -> bool:
    """
    Attach category to transaction.
    """
    all_cats = category_repo.list_all()
    all_txs = tx_repo.list_all()
    find = 0
    for cat in all_cats:
        if cat.name == category_name:
            find = 1
            break
    if find == 0:
        raise ValueError(f"Unknown category: {category_name}")

    find = 0
    for tx in all_txs:
        if tx.id == tx_id:
            find = 1
            break

    if find == 0:
        raise ValueError(f"Unknown transaction: {category_name}")
    return repo.add_link(tx_id, category_name)