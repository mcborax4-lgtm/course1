"""
Тесты для сервиса Инвесткопилка
"""

from src.services import investment_bank


def test_investment_bank_basic() -> None:
    """Базовый тест инвесткопилки"""
    transactions = [
        {"Дата операции": "2024-03-10", "Сумма операции": -1500},
        {"Дата операции": "2024-03-15", "Сумма операции": -2300},
        {"Дата операции": "2024-03-20", "Сумма операции": -801},
        {"Дата операции": "2024-04-01", "Сумма операции": -1000},
    ]

    result = investment_bank("2024-03", transactions, limit=50)

    # Проверяем что вернулся словарь с нужными полями
    assert isinstance(result, dict)
    assert result["month"] == "2024-03"
    assert result["limit"] == 50
    assert result["saved"] == 49.0


def test_investment_bank_with_different_limits() -> None:
    """Тест с разными лимитами округления"""
    transactions = [
        {"Дата операции": "2024-03-10", "Сумма операции": -123},
    ]

    result_10 = investment_bank("2024-03", transactions, limit=10)
    result_50 = investment_bank("2024-03", transactions, limit=50)
    result_100 = investment_bank("2024-03", transactions, limit=100)

    assert result_10["saved"] == 7.0
    assert result_50["saved"] == 27.0
    assert result_100["saved"] == 77.0


def test_investment_bank_no_transactions() -> None:
    """Тест с пустым месяцем"""
    transactions = [
        {"Дата операции": "2024-04-10", "Сумма операции": -1000},
    ]

    result = investment_bank("2024-03", transactions)

    assert result["month"] == "2024-03"
    assert result["saved"] == 0.0
