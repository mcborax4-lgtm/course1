"""
Модуль для формирования JSON-ответа для главной страницы
"""

import json
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List

from .external_api import get_currency_rates, get_stock_prices
from .logger_config import setup_logger

logger = setup_logger(__name__, "views.log")


def get_greeting(current_time: datetime) -> str:
    """
    Возвращает приветствие в зависимости от времени суток
    """
    hour = current_time.hour

    if 5 <= hour < 12:
        return "Доброе утро"
    elif 12 <= hour < 18:
        return "Добрый день"
    elif 18 <= hour < 23:
        return "Добрый вечер"
    else:
        return "Доброй ночи"


def get_card_data(transactions: List[Dict[str, Any]]) -> List[Dict[str, str]]:
    """
    Агрегирует данные по картам
    """
    card_dict: Dict[str, Dict[str, Any]] = {}

    for transaction in transactions:
        # Проверяем, что это расходная операция (отрицательная сумма или есть поле "from")
        amount = transaction.get("Сумма операции", 0)
        if amount >= 0:  # пропускаем доходы
            continue

        # Извлекаем номер карты из поля "from" (последние 4 цифры)
        from_field = transaction.get("from", "")
        if not from_field:
            continue

        # Ищем последние 4 цифры в строке
        import re

        numbers = re.findall(r"\d+", from_field)
        if not numbers:
            continue

        # Берем последние 4 цифры последнего найденного числа
        card_number = numbers[-1]
        last_digits = card_number[-4:] if len(card_number) >= 4 else card_number

        # Суммируем расходы по карте
        abs_amount = abs(amount)
        if last_digits in card_dict:
            card_dict[last_digits]["total_spent"] += abs_amount
        else:
            card_dict[last_digits] = {
                "last_digits": last_digits,
                "total_spent": abs_amount,
                "cashback": 0,  # пока 0, посчитаем потом
            }

    # Считаем кешбэк (1 рубль на каждые 100 рублей)
    result = []
    for card_data in card_dict.values():
        card_data["cashback"] = int(card_data["total_spent"] // 100)
        result.append(card_data)

    # Сортируем по убыванию расходов
    result.sort(key=lambda x: x["total_spent"], reverse=True)

    return result


def top_5_transactions(transactions: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Возвращает топ-5 транзакций по сумме платежа
    """
    # Копируем транзакции и добавляем абсолютную сумму для сортировки
    transactions_with_abs = []
    for t in transactions:
        t_copy = t.copy()
        amount = t.get("Сумма операции", 0)
        t_copy["abs_amount"] = abs(amount)
        transactions_with_abs.append(t_copy)

    # Сортируем по абсолютной сумме (по убыванию)
    sorted_transactions = sorted(transactions_with_abs, key=lambda x: x["abs_amount"], reverse=True)

    # Берём первые 5, удаляем служебное поле abs_amount
    top_5 = []
    for t in sorted_transactions[:5]:
        t_copy = t.copy()
        del t_copy["abs_amount"]
        top_5.append(t_copy)

    return top_5


def load_user_settings() -> Dict[str, Any]:
    """Загружает настройки пользователя из файла"""
    settings_path = Path("user_settings.json")
    if settings_path.exists():
        with open(settings_path, "r", encoding="utf-8") as f:
            data = json.load(f)
            result: Dict[str, Any] = {}
            for key, value in data.items():
                result[str(key)] = value
            return result
    return {"user_currencies": [], "user_stocks": []}


def main_page(date_str: str) -> Dict[str, Any]:
    """
    Главная функция для формирования JSON-ответа
    """
    from datetime import datetime

    from src.utils import read_excel_file

    logger.info(f"Запуск главной страницы для даты: {date_str}")

    # Парсим дату
    try:
        current_date = datetime.strptime(date_str, "%Y-%m-%d %H:%M:%S")
    except ValueError:
        logger.error(f"Неверный формат даты: {date_str}")
        return {"error": "Invalid date format"}

    # Загружаем транзакции
    transactions = read_excel_file("data/operations.xlsx")

    if not transactions:
        logger.warning("Нет данных для анализа")
        return {"error": "No transactions found"}

    # Фильтруем транзакции за период (с начала месяца по указанную дату)
    start_of_month = current_date.replace(day=1, hour=0, minute=0, second=0)

    filtered_transactions = []
    for t in transactions:
        date_str = t.get("Дата операции", "")
        if date_str:
            try:
                t_date = datetime.strptime(str(date_str), "%Y-%m-%d")
                if start_of_month <= t_date <= current_date:
                    filtered_transactions.append(t)
            except (ValueError, TypeError):
                continue

    logger.info(f"Отобрано транзакций за период: {len(filtered_transactions)}")

    # Загружаем настройки пользователя
    settings = load_user_settings()

    # Формируем JSON-ответ
    response = {
        "greeting": get_greeting(current_date),
        "cards": get_card_data(filtered_transactions),
        "top_transactions": top_5_transactions(filtered_transactions),
        "currency_rates": get_currency_rates(settings.get("user_currencies", [])),
        "stock_prices": get_stock_prices(settings.get("user_stocks", [])),
    }

    logger.info("JSON-ответ сформирован успешно")
    return response
