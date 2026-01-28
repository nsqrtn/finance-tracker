"""Service layer logic."""
from datetime import date

from finance import repo
from finance.domain import Category, Transaction


def create_category(name: str) -> None:
    """Create a category."""
    repo.add_category(Category(name=name))


def get_categories() -> list[str]:
    """Get all category names."""
    return [c.name for c in repo.list_categories()]


def remove_category(name: str) -> None:
    """Remove a category."""
    repo.delete_category(name)


def add_transaction(amount: float, category: str, type_: str, desc: str) -> None:
    """Add a transaction."""
    t = Transaction(
        amount=amount,
        category=category,
        type=type_,
        description=desc,
        date=date.today(),
    )
    repo.add_transaction(t)


def remove_transaction(t_id: int) -> None:
    """Remove a transaction."""
    repo.delete_transaction(t_id)


def get_transactions(
    category: str | None = None,
    type_: str | None = None,
    after: date | None = None,
    before: date | None = None,
) -> list[Transaction]:
    """Get filtered transactions."""
    return repo.list_transactions(category, type_, after, before)