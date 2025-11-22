"""CLI"""
# from datetime import datetime
import datetime
import sqlite3
from typing import Annotated

import typer

from src.application.dto.transaction_dto import TransactionDTO
from src.application.use_cases.add_category import add_category
from src.application.use_cases.add_transaction import add_transaction
from src.application.use_cases.list_all_categories import list_category
from src.application.use_cases.list_all_transactions import list_all_transactions
from src.application.use_cases.remove_category import remove_category
from src.application.use_cases.remove_transaction import remove_transaction
from src.application.use_cases.tag_transaction_category import tag_transaction_with_category
from src.infrastructure.repository.sqlit_transaction_category_repo import (
    SQLiteTransactionCategoryRepository,
)
from src.infrastructure.repository.sqlite_category_repo import SQLiteCategoryRepository
from src.infrastructure.repository.sqlite_transaction_repo import SQLiteTransactionRepository

app = typer.Typer()
repo_transaction = SQLiteTransactionRepository("finance.db")
conn = sqlite3.connect("finance.db")
repo_category = SQLiteCategoryRepository(conn)

def parse_date(value: str) -> datetime.date:
    """Parse YYYY-MM-DD to date."""
    try:
        return datetime.datetime.strptime(value, "%Y-%m-%d").date()
    except ValueError as e:
        raise typer.BadParameter("date must be YYYY-MM-DD") from e

TYPES = ['income', 'expense']
@app.command("add")
def add_cmd(
    _type: str = typer.Argument(..., help="Transaction type"),
    amount: float = typer.Argument(..., help="Amount as float"),
    date: str = typer.Argument(..., help="Date YYYY-MM-DD"),
    _note: str = typer.Option("", "--note", "-n", help="Optional note"),
) -> None:
    """Add a new transaction, you will get a id of this transaction"""
    _date = parse_date(date)
    dto = TransactionDTO(
        type=_type,
        amount=amount,
        date=_date,
        note=_note)
    new_id = add_transaction(repo_transaction, dto)
    typer.echo(f"Transaction {new_id} added")

@app.command("list")
def list_cmd(
        _after: str = typer.Option("", "--after", "-a", help="Shows transactions after this date"),
        _before: str = typer.Option("", "--before", "-b", help="Shows transactions "
                                                               "after this date"),
        _type: str = typer.Option("", "--type", "-t", help="Shows transactions of this type"),
        _categories: Annotated[
            list[str] | None,
            typer.Option(
                "--category",
                "-c",
                help="Filter by categories (can repeat flag)",
            ),
        ] = None,
) -> None:
    """Will show list of transactions by some filter"""
    items = list(list_all_transactions(repo_transaction))
    link_repo = SQLiteTransactionCategoryRepository(conn)

    id_list = [tx.id for tx in items if tx.id is not None]
    cats_map = link_repo.get_categories_for_transactions(id_list)

    before = parse_date(_before) if len(_before) > 0 else None
    after = parse_date(_after) if len(_after) > 0 else None
    items_needed = []
    for tx in items:
        if len(_type) > 0 and tx.type != _type:
            continue


        if (before is not None and tx.date > before) or (after is not None and tx.date < after):
            continue

        tx_cats = cats_map.get(tx.id)
        if _categories:
            tx_cats = cats_map.get(tx.id, [])
            if not all(cat in tx_cats for cat in _categories):
                continue
        items_needed.append(tx)
    if not items_needed:
        typer.echo("No transactions found")
        return

    for tx in items_needed:
        cats = ", ".join(cats_map.get(tx.id, [])) if tx.id in cats_map else "-"
        if len(_type) > 0 and tx.type != _type:
            continue
        typer.echo(
            f"{tx.id} | {tx.date.isoformat()} | {tx.type:7} | "
            f"{tx.amount:.2f} | {cats} | {tx.note}"
        )

@app.command("remove")
def remove_cmd(id: str = typer.Argument(..., help="ID of transaction to be removed"),) -> None:
    """Removes a transaction, you should specify id of transaction to be removed"""
    try_remove = remove_transaction(repo_transaction, id)
    link_repo = SQLiteTransactionCategoryRepository(conn)
    link_repo.remove_links_by_transaction(id)
    if not try_remove:
        typer.echo("Transaction not found.")
    else:
        typer.echo(f"Transaction {id} removed")

@app.command("add-category")
def add_categ_cmd(name: str = typer.Argument(..., help="name of category"),) -> None:
    """Add a new category"""
    if not name:
        typer.echo("Category name cannot be empty.")
        return
    if add_category(repo_category, name):
        typer.echo(f"Category {name} added")
    else:
        typer.echo(f"Category {name} already exists.")

@app.command("list-categories")
def list_categ_cmd() -> None:
    """Will show list of all categories"""
    categories = list(list_category(repo_category))
    if not categories:
        typer.echo("No categories.")
    for category in categories:
        typer.echo(f'{category.name} | ')

@app.command("remove-category")
def remove_categ_cmd(id: str = typer.Argument(..., help="ID of category to be removed"),) -> None:
    """Remove category"""
    link_repo = SQLiteTransactionCategoryRepository(conn)
    link_repo.remove_links_by_category(id)
    if remove_category(repo_category, id):
        typer.echo(f"Category {id} removed")
    else:
        typer.echo(f"Category {id} was not found")

@app.command("tag")
def tag_cmd(
    tx_id: str = typer.Argument(..., help="Transaction ID (from list)"),
    category: str = typer.Argument(..., help="Existing category name"),
) -> None:
    """Attach existing category to a transaction."""
    link_repo = SQLiteTransactionCategoryRepository(conn)
    try:
        created = tag_transaction_with_category(
            repo=link_repo,
            category_repo=repo_category,
            tx_repo=repo_transaction,
            tx_id=tx_id,
            category_name=category,
        )
    except ValueError as e:
        typer.echo(str(e))
        return

    if created:
        typer.echo(f"Category '{category}' tagged to transaction {tx_id}")
    else:
        typer.echo(f"Transaction {tx_id} already has category '{category}'")