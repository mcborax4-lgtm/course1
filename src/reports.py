"""
Отчеты по тратам
"""
from typing import Optional, Dict, Any, Callable
from functools import wraps
import json
import pandas as pd
from datetime import datetime, timedelta
from pathlib import Path
from .logger_config import setup_logger

logger = setup_logger(__name__, 'reports.log')


def report_to_file(filename: Optional[str] = None) -> Callable:
    """Декоратор для сохранения отчета в файл"""

    def decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            result = func(*args, **kwargs)

            # Конвертируем numpy типы в Python типы для JSON
            if isinstance(result, dict):
                result = json.loads(json.dumps(result, default=lambda x: float(x) if hasattr(x, 'item') else x))

            file_name = filename or f"report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
            file_path = Path("reports") / file_name
            file_path.parent.mkdir(exist_ok=True)

            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(result, f, ensure_ascii=False, indent=2)

            logger.info(f"Отчет сохранен в {file_path}")
            return result

        return wrapper

    return decorator


@report_to_file()
def spending_by_category(transactions: pd.DataFrame, category: str, date: Optional[str] = None) -> Dict[str, Any]:
    """Анализирует траты по категории за последние 3 месяца."""
    if date is None:
        end_date = datetime.now()
    else:
        end_date = datetime.strptime(date, "%Y-%m-%d")

    start_date = end_date - timedelta(days=90)

    logger.info(f"Анализ категории '{category}' с {start_date.date()} по {end_date.date()}")

    # Убеждаемся что даты в правильном формате
    if "Дата операции" in transactions.columns:
        # Пробуем разные форматы дат
        try:
            transactions["Дата"] = pd.to_datetime(transactions["Дата операции"], format="%d.%m.%Y", errors='coerce')
        except:
            try:
                transactions["Дата"] = pd.to_datetime(transactions["Дата операции"], format="%Y-%m-%d", errors='coerce')
            except:
                transactions["Дата"] = pd.to_datetime(transactions["Дата операции"], errors='coerce')

    # Фильтруем по дате и категории
    mask = (
            (transactions["Категория"] == category) &
            (transactions["Дата"] >= pd.Timestamp(start_date)) &
            (transactions["Дата"] <= pd.Timestamp(end_date))
    )

    filtered = transactions[mask]

    if filtered.empty:
        logger.warning(f"Нет транзакций по категории '{category}' за указанный период")
        return {
            "category": category,
            "period": {
                "from": start_date.strftime("%Y-%m-%d"),
                "to": end_date.strftime("%Y-%m-%d")
            },
            "total_spent": 0.0,
            "transactions_count": 0,
            "average": 0.0
        }

    total_spent = filtered["Сумма операции"].sum()
    total_spent_abs = abs(total_spent) if total_spent < 0 else total_spent

    result = {
        "category": category,
        "period": {
            "from": start_date.strftime("%Y-%m-%d"),
            "to": end_date.strftime("%Y-%m-%d")
        },
        "total_spent": float(total_spent_abs),
        "transactions_count": int(len(filtered)),
        "average": float(total_spent_abs / len(filtered)) if len(filtered) > 0 else 0.0
    }

    return result