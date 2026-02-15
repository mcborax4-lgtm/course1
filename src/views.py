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