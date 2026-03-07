# Анализ банковских транзакций

Курсовой Python-проект для анализа банковских операций, формирования JSON-ответов, расчёта накоплений и генерации отчетов.

## Установка

```bash
poetry install
```

Создать `.env` по примеру `.env.example`.

## Что умеет проект

- загружает банковские транзакции из Excel
- формирует JSON-ответ для главной страницы
- считает накопления по механике «Инвесткопилки»
- строит отчет по тратам за выбранную категорию
- получает курсы валют и цены акций
- ведёт логирование работы модулей
- покрыт тестами


## Запуск проекта

```bash
poetry run python main.py
```

## Инвесткопилка
``` python
from src.services import investment_bank
saved = investment_bank("2024-03", transactions, limit=50)
```
## Отчет по категории
```py
from src.reports import spending_by_category
report = spending_by_category(df, "Супермаркеты")
```


## Структура проекта

```text
src/
├── views.py          # формирование JSON-ответа для главной страницы
├── services.py       # бизнес-логика инвесткопилки
├── reports.py        # отчеты по тратам
├── utils.py          # загрузка данных из Excel
├── external_api.py   # курсы валют и цены акций
├── logger_config.py  # настройка логирования

data/
├── operations.xlsx   # входные данные

tests/                # тесты проекта
main.py               # демонстрация работы проекта
README.md
pyproject.toml
```
## Технологии

- Python
- pandas
- requests
- yfinance
- pytest
- poetry
- logging
- JSON
- openpyxl

## Примеры использования

### Главная страница

```python
from src.views import main_page

result = main_page("2024-03-15 12:00:00")
print(result)
```

### Инвесткопилка

```python
from src.services import investment_bank

saved = investment_bank("2024-03", transactions, limit=50)
print(saved)
```

### Отчет по категории

```python
from src.reports import spending_by_category

report = spending_by_category(df, "Супермаркеты", "2024-03-15")
print(report)
```

## Тестирование

```bash
pytest tests/ -v --cov=src
```

## Пример ответа API
```json
{
  "category": "Супермаркеты",
  "period": {
    "from": "2023-12-16",
    "to": "2024-03-15"
  },
  "total_spent": 0.0,
  "transactions_count": 0,
  "average": 0
}
```
## Автор

Максим Малышев  
Начинающий Python-разработчик / IT Support

GitHub: https://github.com/mcborax4-lgtm