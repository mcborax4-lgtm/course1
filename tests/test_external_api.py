from unittest.mock import MagicMock, patch

import requests

from src.external_api import get_currency_rates, get_stock_prices


@patch("src.external_api.requests.get")
def test_get_currency_rates_success(mock_get: MagicMock) -> None:
    """Тест успешного получения курсов."""
    mock_response = MagicMock()
    mock_response.json.return_value = {"rates": {"USD": 0.013, "EUR": 0.011}}
    mock_response.raise_for_status.return_value = None
    mock_get.return_value = mock_response

    result = get_currency_rates(["USD", "EUR"])

    assert "USD" in result
    assert "EUR" in result
    assert result["USD"] > 0
    assert result["EUR"] > 0


@patch("src.external_api.requests.get")
def test_get_currency_rates_error(mock_get: MagicMock) -> None:
    """Тест при ошибке API."""
    mock_get.side_effect = requests.RequestException("API error")

    result = get_currency_rates(["USD", "EUR"])

    assert result == {"USD": 0.0, "EUR": 0.0}


@patch("yfinance.Ticker")
def test_get_stock_prices_success(mock_ticker: MagicMock) -> None:
    """Тест успешного получения цен акций."""
    import pandas as pd

    df = pd.DataFrame({"Close": [150.50]})

    mock_stock = MagicMock()
    mock_stock.history.return_value = df
    mock_ticker.return_value = mock_stock

    result = get_stock_prices(["AAPL"])

    assert "AAPL" in result
    assert result["AAPL"] == 150.50
