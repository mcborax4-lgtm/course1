"""
Главный модуль для демонстрации всех функций проекта
"""

import pandas as pd

from src.reports import spending_by_category
from src.services import investment_bank
from src.utils import read_excel_file
from src.views import main_page


def main() -> None:
    """Запускает все функции проекта."""
    print("=" * 50)
    print("КУРСОВАЯ РАБОТА: Анализ банковских транзакций")
    print("=" * 50)

    # Загружаем данные
    transactions = read_excel_file("data/operations.xlsx")
    print(f"\n✅ Загружено транзакций: {len(transactions)}")

    # 1. Главная страница
    print("\n" + "-" * 30)
    print("1. ГЛАВНАЯ СТРАНИЦА")
    print("-" * 30)
    result = main_page("2024-03-15 12:00:00")
    print(f"Приветствие: {result.get('greeting')}")
    print(f"Карт найдено: {len(result.get('cards', []))}")
    print(f"Курсы валют: {result.get('currency_rates')}")

    # 2. Инвесткопилка
    print("\n" + "-" * 30)
    print("2. ИНВЕСТКОПИЛКА")
    print("-" * 30)
    saved = investment_bank("2024-03", transactions, limit=50)
    print(f"Накоплено за март 2024: {saved.get('saved')} руб.")

    # 3. Отчет по категории
    print("\n" + "-" * 30)
    print("3. ОТЧЕТ ПО КАТЕГОРИИ")
    print("-" * 30)
    # Преобразуем в DataFrame для отчета
    df = pd.DataFrame(transactions)
    report = spending_by_category(df, "Супермаркеты", "2024-03-15")

    print(f"Категория: {report['category']}")
    print(f"Потрачено: {report['total_spent']} руб.")
    print(f"Транзакций: {report['transactions_count']}")

    print("\n" + "=" * 50)
    print("✅ Все функции выполнены успешно!")
    print("=" * 50)


if __name__ == "__main__":
    main()
