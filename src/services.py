"""
Сервис для расчета накоплений через Инвесткопилку
"""
from datetime import datetime
from typing import List, Dict, Any
from .logger_config import setup_logger

logger = setup_logger(__name__, 'services.log')


def investment_bank(month: str, transactions: List[Dict[str, Any]], limit: int = 50) -> float:
    """
    Рассчитывает сумму, которая отложится в Инвесткопилку за указанный месяц
    """
    total_saved = 0.0

    for transaction in transactions:
        # Проверяем дату операции
        date_str = transaction.get("Дата операции", "")
        if not date_str or not date_str.startswith(month):
            continue

        # Берем сумму операции (только расходы)
        amount = transaction.get("Сумма операции", 0)
        if amount >= 0:  # пропускаем доходы
            continue

        abs_amount = abs(amount)

        # Округляем вверх до ближайшего кратного limit
        rounded = ((abs_amount + limit - 1) // limit) * limit
        diff = rounded - abs_amount

        total_saved += diff
        logger.debug(f"Транзакция: {abs_amount} -> {rounded}, добавлено: {diff}")

    logger.info(f"За месяц {month} накоплено: {total_saved}")
    return round(total_saved, 2)