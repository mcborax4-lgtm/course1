"""
Модуль для получения курсов валют и цен акций
"""
import os
import requests
import yfinance as yf
from typing import Dict, Any
from dotenv import load_dotenv
from .logger_config import setup_logger

load_dotenv()
logger = setup_logger(__name__, 'external_api.log')


def get_currency_rates(currencies: list[str]) -> Dict[str, float]:
    """
    Получает курсы валют к RUB через API
    """
    result = {}

    # Используем бесплатное API без ключа (exchangerate-api.com)
    base_url = "https://api.exchangerate-api.com/v4/latest/RUB"

    try:
        response = requests.get(base_url, timeout=10)
        response.raise_for_status()
        data = response.json()

        # Для каждой валюты берём обратный курс (RUB -> валюта)
        for currency in currencies:
            if currency in data.get("rates", {}):
                # API даёт курс RUB к валюте, нам нужен наоборот
                rub_to_currency = data["rates"][currency]
                result[currency] = round(1 / rub_to_currency, 2)
            else:
                result[currency] = 0.0
                logger.warning(f"Валюта {currency} не найдена в ответе API")

    except requests.RequestException as e:
        logger.error(f"Ошибка получения курсов валют: {e}")
        # Возвращаем нули при ошибке
        for currency in currencies:
            result[currency] = 0.0

    return result


def get_stock_prices(stocks: list[str]) -> Dict[str, float]:
    """
    Получает цены акций через yfinance
    """
    import yfinance as yf

    result = {}

    for ticker in stocks:
        try:
            stock = yf.Ticker(ticker)
            # Берём последнюю цену закрытия
            hist = stock.history(period="1d")
            if not hist.empty:
                price = hist["Close"].iloc[-1]
                result[ticker] = round(price, 2)
            else:
                result[ticker] = 0.0
                logger.warning(f"Нет данных для {ticker}")
        except Exception as e:
            logger.error(f"Ошибка получения цены для {ticker}: {e}")
            result[ticker] = 0.0

    return result