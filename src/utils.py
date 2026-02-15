"""
Утилиты для загрузки данных из Excel
"""

from pathlib import Path
from typing import Any, Dict, List, Union

import pandas as pd

from .logger_config import setup_logger

logger = setup_logger(__name__, "utils.log")


def read_excel_file(file_path: Union[str, Path]) -> List[Dict[str, Any]]:
    """
    Загружает данные из Excel-файла
    """
    logger.info(f"Загрузка файла: {file_path}")

    if not Path(file_path).exists():
        logger.error(f"Файл не найден: {file_path}")
        return []

    try:
        df = pd.read_excel(file_path)
        df = df.where(pd.notnull(df), None)
        # Заменяем NaN на None, чтобы JSON не ругался
        df = df.where(pd.notnull(df), None)
        data: List[Dict[str, Any]] = df.to_dict("records")
        logger.info(f"Загружено {len(data)} записей")
        return data
    except Exception as e:
        logger.error(f"Ошибка загрузки Excel: {e}")
        return []
