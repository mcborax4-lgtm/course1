"""
Модуль для формирования JSON-ответа для главной страницы
"""
from datetime import datetime
from typing import List, Dict, Any
from .logger_config import setup_logger

logger = setup_logger(__name__, 'views.log')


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
    card_dict = {}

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
        numbers = re.findall(r'\d+', from_field)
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
                "cashback": 0  # пока 0, посчитаем потом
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
    sorted_transactions = sorted(
        transactions_with_abs,
        key=lambda x: x["abs_amount"],
        reverse=True
    )

    # Берём первые 5, удаляем служебное поле abs_amount
    top_5 = []
    for t in sorted_transactions[:5]:
        t_copy = t.copy()
        del t_copy["abs_amount"]
        top_5.append(t_copy)

    return top_5