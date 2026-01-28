from typer.testing import CliRunner
from finance import services, repo
from finance.cli import app

runner = CliRunner()

def test_domain_models():
    from finance.domain import Category, Transaction
    c = Category("Food")
    assert c.name == "Food"
    t = Transaction(100, "test", "Food", "2023-01-01", "expense")
    assert t.amount == 100

def test_repo_categories(temp_db):
    # Test DB direct access
    from finance.domain import Category
    repo.add_category(Category("Food"), temp_db)
    cats = repo.list_categories(temp_db)
    assert len(cats) == 1
    assert cats[0].name == "Food"
    
    repo.delete_category("Food", temp_db)
    assert len(repo.list_categories(temp_db)) == 0

def test_services_flow(temp_db):
    # Mock repo's DB path globally for service calls
    original_func = repo.get_connection
    repo.get_connection = lambda x=None: original_func(temp_db)
    
    try:
        services.create_category("Salary")
        assert "Salary" in services.get_categories()
        
        services.add_transaction(500, "Salary", "income", "Payday")
        txs = services.get_transactions()
        assert len(txs) == 1
        assert txs[0].amount == 500
        
        # Test delete transaction
        t_id = txs[0].id
        services.remove_transaction(t_id)
        assert len(services.get_transactions()) == 0

        # Test Filters
        services.add_transaction(100, "Salary", "expense", "Food")
        assert len(services.get_transactions(type_="expense")) == 1
        assert len(services.get_transactions(category="Salary")) == 1
        
        services.remove_category("Salary")
        assert "Salary" not in services.get_categories()
    finally:
        repo.get_connection = original_func

def test_cli_integration(temp_db):
    # Monkeypatch repo within CLI context
    original_func = repo.get_connection
    repo.get_connection = lambda x=None: original_func(temp_db)

    try:
        # 1. Init
        result = runner.invoke(app, ["init"])
        assert result.exit_code == 0
        
        # 2. Add Category
        result = runner.invoke(app, ["add-category", "Food"])
        assert result.exit_code == 0
        assert "Added category" in result.stdout
        
        # 3. List Categories
        result = runner.invoke(app, ["list-categories"])
        assert "Food" in result.stdout

        # 4. Add Transaction
        result = runner.invoke(app, ["add", "100", "Food", "expense"])
        assert result.exit_code == 0
        
        # 5. List Transaction and get ID
        result = runner.invoke(app, ["list"])
        assert "100" in result.stdout
        
        # 6. Remove Transaction (assuming ID 1)
        result = runner.invoke(app, ["remove", "1"])
        assert result.exit_code == 0
        assert "removed" in result.stdout

        # 7. Remove Category
        result = runner.invoke(app, ["remove-category", "Food"])
        assert result.exit_code == 0
        assert "removed" in result.stdout
        
    finally:
        repo.get_connection = original_func