"""
Тесты для модуля utils
"""

import os
import tempfile
from typing import Generator

import pandas as pd
import pytest

from src.utils import read_excel_file


@pytest.fixture
def sample_excel_file() -> Generator[str, None, None]:
    """Создаёт временный Excel-файл с тестовыми данными"""
    data = {
        "Дата операции": ["2024-03-10", "2024-03-11"],
        "Сумма операции": [100.0, 200.0],
        "Категория": ["Переводы", "Супермаркеты"],
        "Описание": ["Зачисление зарплаты", "Покупка продуктов"],
    }
    df = pd.DataFrame(data)

    with tempfile.NamedTemporaryFile(suffix=".xlsx", delete=False) as tmp:
        df.to_excel(tmp.name, index=False)
        temp_path = tmp.name

    yield temp_path
    os.unlink(temp_path)


def test_read_excel_file_success(sample_excel_file: str) -> None:
    """Тест успешного чтения Excel"""
    result = read_excel_file(sample_excel_file)
    assert len(result) == 2
    assert result[0]["Дата операции"] == "2024-03-10"
    assert result[0]["Сумма операции"] == 100.0


def test_read_excel_file_not_found() -> None:
    """Тест при отсутствии файла"""
    result = read_excel_file("nonexistent.xlsx")
    assert result == []
