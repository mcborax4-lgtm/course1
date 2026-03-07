# Курсовая работа: Анализ банковских транзакций

## Описание
Проект для анализа банковских транзакций с веб-интерфейсом (JSON-ответы), сервисами и отчетами.

## Установка
1. poetry install
2. Создать .env файл (по примеру .env.example)

## Использование

### Главная страница
```python
from src.views import main_page
result = main_page("2024-03-15 12:00:00")
print(result)
```

## Запуск проекта

```bash
poetry run python main.py
```
`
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


## Тестирование
``` bash
   pytest tests/ -v --cov=src
```

## Структура проекта

```
src/
 ├── views.py          # веб-страницы (JSON ответы)
 ├── services.py       # сервисы (инвесткопилка)
 ├── reports.py        # генерация отчетов
 ├── utils.py          # загрузка и обработка данных
 ├── external_api.py   # работа с внешними API
 ├── logger_config.py  # конфигурация логирования

data/
 └── operations.xlsx   # данные транзакций
```
## Технологии

- Python 3.13
- pandas
- pytest
- poetry
- logging
- JSON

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