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

## Структура
`views.py` - веб-страницы (JSON для фронтенда)

`services.py` - сервисы (Инвесткопилка)

`reports.py` - отчеты с декоратором

`utils.py` - загрузка данных

`external_api.py` - курсы валют и акции
