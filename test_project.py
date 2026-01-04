import pytest
from project import is_valid_date, add_transaction, add_investment

def test_is_valid_date():
    # Valid dates
    assert is_valid_date("2023-01-01") == True
    assert is_valid_date("2023-12-31") == True
    assert is_valid_date("2023-02-28") == True  # Valid leap year date
    assert is_valid_date("2023-02-29") == False  # Invalid leap year date

    # Invalid formats
    assert is_valid_date("2023/01/01") == False
    assert is_valid_date("2023-13-01") == False
    assert is_valid_date("2023-01-32") == False
    assert is_valid_date("2023-01") == False
    assert is_valid_date("2023-01-01 12:00:00") == False

def test_add_transaction():
    transactions = []
    balance = 0

    # Test adding a new transaction
    result, balance = add_transaction(transactions, balance, 100.0, '2023-01-01')
    assert result == [(100.0, '2023-01-01')]
    assert balance == 100.0

    # Test adding another transaction on the same date
    result, balance = add_transaction(transactions, balance, 200.0, '2023-01-01')
    assert result == [(300.0, '2023-01-01')]
    assert balance == 300.0

    # Test adding a transaction with a different date
    result, balance = add_transaction(transactions, balance, 50.0, '2023-01-02')
    assert result == [(300.0, '2023-01-01'), (50.0, '2023-01-02')]
    assert balance == 350.0

    # Test adding a negative transaction (expense)
    result, balance = add_transaction(transactions, balance, -50.0, '2023-01-03')
    assert result == [(300.0, '2023-01-01'), (50.0, '2023-01-02'), (-50.0, '2023-01-03')]
    assert balance == 300.0

def test_add_investment():
    investments = []
    balance = 0

    # Test adding a new investment
    result, balance = add_investment(investments, balance, -100.0, '2023-01-01')
    assert result == [(-100.0, '2023-01-01')]
    assert balance == -100.0

    # Test adding another investment on the same date
    result, balance = add_investment(investments, balance, -200.0, '2023-01-01')
    assert result == [(-300.0, '2023-01-01')]
    assert balance == -300.0

    # Test adding an investment with a different date
    result, balance = add_investment(investments, balance, -50.0, '2023-01-02')
    assert result == [(-300.0, '2023-01-01'), (-50.0, '2023-01-02')]
    assert balance == -350.0

    # Test adding a positive investment return
    result, balance = add_investment(investments, balance, 50.0, '2023-01-03')
    assert result == [(-300.0, '2023-01-01'), (-50.0, '2023-01-02'), (50.0, '2023-01-03')]
    assert balance == -300.0


pytest.main()