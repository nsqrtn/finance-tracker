import pytest
from pathlib import Path
from finance import repo

@pytest.fixture
def temp_db(tmp_path: Path) -> Path:
    """Create a temporary database for tests."""
    db_file = tmp_path / "test_finance.db"
    repo.init_db(db_file)
    return db_file
