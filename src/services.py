"""
Сервис для расчета накоплений через Инвесткопилку
"""

from typing import Any, Dict, List

from .logger_config import setup_logger

logger = setup_logger(__name__, "services.log")


def investment_bank(month: str, transactions: List[Dict[str, Any]], limit: int = 50) -> Dict[str, Any]:
    """
    Рассчитывает сумму, которая отложится в Инвесткопилку за указанный месяц
    """
    total_saved = 0.0

    for transaction in transactions:
        date_str = transaction.get("Дата операции", "")
        if not date_str.startswith(month):
            continue

        amount = transaction.get("Сумма операции", 0)

        try:
            amount_float = float(amount)
        except (ValueError, TypeError):
            continue

        if amount_float >= 0:
            continue

        abs_amount = abs(amount_float)

        remainder = abs_amount % limit
        if remainder > 0:
            round_up = limit - remainder
            total_saved += round_up
            logger.debug(f"Транзакция: {abs_amount} -> {abs_amount + round_up}, добавлено: {round_up}")

    saved = round(float(total_saved), 2)
    logger.info(f"За месяц {month} накоплено: {saved}")

    return {"month": month, "limit": limit, "saved": saved}
