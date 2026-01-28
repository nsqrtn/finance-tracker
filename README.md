# 💰 Finance Tracker CLI

A clean, command-line personal finance tracker built with **Python 3.12** and **Typer**.
It helps you manage income and expenses, organize them by categories, and filter transactions using a local **SQLite** database.

## 🚀 Features

-   **Transactions**: Add, remove, and list income/expenses.
-   **Filtering**: Filter by category, type (income/expense), and date range.
-   **Categories**: Manage custom categories for your finances.
-   **Persistence**: Data is saved locally in `finance.db` (SQLite).
-   **Quality**: 100% test coverage, strictly typed, linted.

## 🛠 Architecture

This project follows the **4-Layer Dependency Rule** (Clean Architecture):

1.  **Domain** (`src/finance/domain.py`)\
    Pure data models (`Transaction`, `Category`). No dependencies.

2.  **Infrastructure** (`src/finance/repo.py`)\
    Database implementation using raw `sqlite3`.

3.  **Application** (`src/finance/services.py`)\
    Business logic and use cases. Connects Domain and Infrastructure.

4.  **Presentation** (`src/finance/cli.py`)\
    CLI interface built using **Typer** and **Rich**.

## 📦 Installation & Setup

This project uses `uv` for fast and efficient package management.

### 1. Clone the repository

``` bash
git clone https://github.com/nsqrtn/finance-tracker.git
cd finance-tracker
```

### 2. Install dependencies

``` bash
uv pip install -e .
uv sync
```

## 🖥 Usage Guide

All commands are run via:

``` bash
uv run finance-tracker
```

### 1. Initialize the Database

``` bash
uv run finance-tracker init
```

### 2. Manage Categories

``` bash
uv run finance-tracker add-category "Food" uv run finance-tracker add-category "Work" uv run finance-tracker list-categories uv run finance-tracker remove-category "Work"
```

### 3. Manage Transactions

``` bash
uv run finance-tracker add 5000 "Work" income --desc "September Salary"
uv run finance-tracker add 150 "Food" expense --desc "Business Lunch"
uv run finance-tracker remove 1
```

### 4. Reporting & Filters

``` bash
uv run finance-tracker list
uv run finance-tracker list --type expense
uv run finance-tracker list --category Food
```

## ✅ Quality Gates

### Lint

``` bash
uv run ruff check .
```

### Static Analysis

``` bash
uv run pyrefly check src --search-path .
```

### Testing

``` bash
uv run pytest --cov=src
```

## 📂 Project Structure

    lab02-pet-project/
    ├── pyproject.toml
    ├── .gitignore
    ├── README.md
    ├── tests/
    │   ├── conftest.py
    │   └── test_full.py
    └── src/
        ├── main.py
        └── finance/
            ├── cli.py
            ├── services.py
            ├── repo.py
            └── domain.py
