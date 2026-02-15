"""
Тесты для модуля views
"""
import pytest
from datetime import datetime
from src.views import get_greeting, get_card_data, top_5_transactions


@pytest.mark.parametrize(
    "hour, expected",
    [
        (6, "Доброе утро"),
        (10, "Доброе утро"),
        (12, "Добрый день"),
        (15, "Добрый день"),
        (18, "Добрый вечер"),
        (22, "Добрый вечер"),
        (2, "Доброй ночи"),
        (4, "Доброй ночи"),
    ]
)
def test_get_greeting(hour, expected):
    """Тест приветствия в разное время"""
    dt = datetime(2024, 3, 15, hour, 0, 0)
    assert get_greeting(dt) == expected


def test_get_card_data():
    """Тест агрегации данных по картам"""
    transactions = [
        {"from": "Visa 1234567890123456", "Сумма операции": -1500},
        {"from": "Visa 1234567890123456", "Сумма операции": -500},
        {"from": "MasterCard 9876543210987654", "Сумма операции": -2000},
        {"from": "Счет 12345678901234567890", "Сумма операции": 5000},  # доход, игнорируется
        {"from": "", "Сумма операции": -100},  # без номера, игнорируется
    ]

    result = get_card_data(transactions)

    assert len(result) == 2

    # Превращаем результат в словарь для удобства проверки
    result_dict = {item["last_digits"]: item for item in result}

    # Проверяем данные по Visa
    assert "3456" in result_dict
    assert result_dict["3456"]["total_spent"] == 2000
    assert result_dict["3456"]["cashback"] == 20

    # Проверяем данные по MasterCard
    assert "7654" in result_dict
    assert result_dict["7654"]["total_spent"] == 2000
    assert result_dict["7654"]["cashback"] == 20

def test_top_5_transactions():
    """Тест топ-5 транзакций"""
    transactions = [
        {"id": 1, "Сумма операции": -1000},
        {"id": 2, "Сумма операции": -5000},
        {"id": 3, "Сумма операции": -200},
        {"id": 4, "Сумма операции": 3000},  # доход, но тоже участвует
        {"id": 5, "Сумма операции": -1500},
        {"id": 6, "Сумма операции": -2500},
        {"id": 7, "Сумма операции": -50},
        ]
    result = top_5_transactions(transactions)
    assert len(result) == 5
    # Проверяем что суммы идут по убыванию
    amounts = [abs(t["Сумма операции"]) for t in result]
    assert amounts == sorted(amounts, reverse=True)
    assert amounts == [5000, 3000, 2500, 1500, 1000]


def test_main_page():
    """Тест главной страницы."""
    from src.views import main_page

    result = main_page("2024-03-15 12:00:00")

    # Проверяем структуру ответа
    assert "greeting" in result
    assert "cards" in result
    assert "top_transactions" in result
    assert "currency_rates" in result
    assert "stock_prices" in result

    # Проверяем приветствие
    assert result["greeting"] in ["Доброе утро", "Добрый день", "Добрый вечер", "Доброй ночи"]