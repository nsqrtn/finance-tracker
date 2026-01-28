"""Domain models."""
from dataclasses import dataclass
from datetime import date


@dataclass
class Category:
    """Category domain model."""

    name: str


@dataclass
class Transaction:
    """Transaction domain model."""

    amount: float
    description: str
    category: str
    date: date
    type: str
    id: int | None = None