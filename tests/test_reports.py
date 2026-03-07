"""
Тесты для отчетов
"""

from pathlib import Path

import pandas as pd

from src.reports import report_to_file, spending_by_category


def test_spending_by_category() -> None:
    """Тест отчета по категории"""
    data = {
        "Дата операции": ["10.03.2024", "15.02.2024", "20.01.2024", "01.12.2023"],
        "Категория": ["Супермаркеты", "Супермаркеты", "Рестораны", "Супермаркеты"],
        "Сумма операции": [-1500, -2000, -800, -1000],
    }
    df = pd.DataFrame(data)

    result = spending_by_category(df, "Супермаркеты", "2024-03-15")

    assert result["category"] == "Супермаркеты"
    assert result["total_spent"] == 3500.0  # 1500 + 2000
    assert result["transactions_count"] == 2


def test_report_decorator(tmp_path: Path) -> None:
    """Тест декоратора для сохранения отчета"""

    @report_to_file(str(tmp_path / "test_report.json"))
    def test_func() -> dict:
        return {"test": "data"}

    result = test_func()

    assert result == {"test": "data"}
    assert (tmp_path / "test_report.json").exists()
