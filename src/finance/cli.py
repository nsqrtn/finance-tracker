"""CLI entry point."""
from datetime import datetime

import typer
from rich.console import Console
from rich.table import Table

from finance import repo, services

app = typer.Typer(help="Finance Tracker CLI")
console = Console()


@app.command()
def init() -> None:
    """Initialize DB."""
    repo.init_db()
    console.print("[green]DB initialized[/green]")


@app.command()
def add_category(name: str) -> None:
    """Add category."""
    try:
        services.create_category(name)
        console.print(f"[green]Added category: {name}[/green]")
    except Exception as e:
        console.print(f"[red]Error: {e}[/red]")


@app.command()
def remove_category(name: str) -> None:
    """Remove a category."""
    try:
        services.remove_category(name)
        console.print(f"[green]Category '{name}' removed.[/green]")
    except Exception as e:
        console.print(f"[red]Error: {e}[/red]")


@app.command()
def list_categories() -> None:
    """List categories."""
    table = Table("Name")
    for name in services.get_categories():
        table.add_row(name)
    console.print(table)


@app.command()
def add(amount: float, category: str, type: str, desc: str = "No desc") -> None:
    """Add transaction."""
    try:
        services.add_transaction(amount, category, type, desc)
        console.print("[green]Transaction added[/green]")
    except Exception as e:
        console.print(f"[red]Error: {e}[/red]")


@app.command()
def remove(id: int) -> None:
    """Remove a transaction by ID."""
    try:
        services.remove_transaction(id)
        console.print(f"[green]Transaction {id} removed.[/green]")
    except Exception as e:
        console.print(f"[red]Error: {e}[/red]")


@app.command("list")
def list_cmd(
    category: str | None = None,
    type: str | None = None,
    after: datetime | None = None,
    before: datetime | None = None,
) -> None:
    """List transactions."""
    after_d = after.date() if after else None
    before_d = before.date() if before else None

    rows = services.get_transactions(category, type, after_d, before_d)
    table = Table("ID", "Date", "Type", "Category", "Amount", "Desc")
    for t in rows:
        color = "green" if t.type == "income" else "red"
        table.add_row(
            str(t.id),
            str(t.date),
            t.type,
            t.category,
            f"[{color}]{t.amount}[/{color}]",
            t.description,
        )
    console.print(table)
