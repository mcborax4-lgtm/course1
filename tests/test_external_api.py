"""
Тесты для модуля external_api.
"""
"""
Тесты для модуля external_api.
"""
import pytest
from unittest.mock import patch, MagicMock
import pandas as pd
from src.external_api import get_currency_rates, get_stock_prices


@patch('src.external_api.requests.get')
def test_get_currency_rates_success(mock_get):
    """Тест успешного получения курсов."""
    # Настраиваем мок
    mock_response = MagicMock()
    mock_response.json.return_value = {
        "rates": {
            "USD": 0.013,
            "EUR": 0.011
        }
    }
    mock_response.raise_for_status.return_value = None
    mock_get.return_value = mock_response

    # Вызываем функцию
    result = get_currency_rates(["USD", "EUR"])

    # Проверяем
    assert "USD" in result
    assert "EUR" in result
    assert result["USD"] > 0
    assert result["EUR"] > 0


@patch('src.external_api.requests.get')
def test_get_currency_rates_error(mock_get):
    """Тест при ошибке API."""
    # Просто делаем так, чтобы requests.get выбросил исключение
    import requests
    mock_get.side_effect = requests.RequestException("API error")

    # Вызываем функцию
    result = get_currency_rates(["USD", "EUR"])

    # Проверяем что вернулись нули
    assert result == {"USD": 0.0, "EUR": 0.0}


@patch('yfinance.Ticker')
def test_get_stock_prices_success(mock_ticker):
    """Тест успешного получения цен акций."""
    # Создаём DataFrame с одной строкой
    import pandas as pd
    df = pd.DataFrame({"Close": [150.50]})

    # Настраиваем мок
    mock_stock = MagicMock()
    mock_stock.history.return_value = df
    mock_ticker.return_value = mock_stock

    # Вызываем функцию
    result = get_stock_prices(["AAPL"])

    # Проверяем
    assert "AAPL" in result
    assert result["AAPL"] == 150.50