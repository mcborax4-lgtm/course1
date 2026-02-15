"""
Тесты для модуля views.
"""
import pytest
from datetime import datetime
from src.views import get_greeting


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
    """Тест приветствия в разное время."""
    dt = datetime(2024, 3, 15, hour, 0, 0)
    assert get_greeting(dt) == expected
