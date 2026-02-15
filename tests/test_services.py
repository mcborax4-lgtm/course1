"""
Тесты для сервиса Инвесткопилка
"""
import pytest
from src.services import investment_bank


def test_investment_bank_basic():
    """Базовый тест инвесткопилки"""
    transactions = [
        {"Дата операции": "2024-03-10", "Сумма операции": -1500},
        {"Дата операции": "2024-03-15", "Сумма операции": -2300},
        {"Дата операции": "2024-03-20", "Сумма операции": -800},
        {"Дата операции": "2024-04-01", "Сумма операции": -1000},  # другой месяц
    ]

    result = investment_bank("2024-03", transactions, limit=50)

    # 1500 -> 1500 (ровно), 2300 -> 2300 (ровно), 800 -> 850 (+50)
    assert result == 50.0


def test_investment_bank_with_different_limits():
    """Тест с разными лимитами округления."""
    transactions = [
        {"Дата операции": "2024-03-10", "Сумма операции": -123},
    ]

    result_10 = investment_bank("2024-03", transactions, limit=10)
    result_50 = investment_bank("2024-03", transactions, limit=50)
    result_100 = investment_bank("2024-03", transactions, limit=100)

    # 123 -> 130 (+7), 123 -> 150 (+27), 123 -> 200 (+77)
    assert result_10 == 7.0
    assert result_50 == 27.0
    assert result_100 == 77.0


def test_investment_bank_no_transactions():
    """Тест с пустым месяцем"""
    transactions = [
        {"Дата операции": "2024-04-10", "Сумма операции": -1000},
    ]

    result = investment_bank("2024-03", transactions)
    assert result == 0.0