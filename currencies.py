"""
Business logic: get_currencies function.

Функция:
- делает запрос к API ЦБ РФ;
- вытаскивает словарь Valute;
- возвращает словарь вида {"USD": 93.25, "EUR": 101.7};
- выбрасывает понятные исключения без логирования.

Всё логирование выполняется декоратором @logger.
"""

from typing import Dict, List
import sys

import requests

from logger_decorator import logger


@logger(handle=sys.stdout)
def get_currencies(
    currency_codes: List[str],
    url: str = "https://www.cbr-xml-daily.ru/daily_json.js",
    timeout: float = 5.0,
) -> Dict[str, float]:
    """
    Получить курсы указанных валют с API ЦБ РФ.

    :param currency_codes: список кодов валют, например ["USD", "EUR"]
    :param url: URL API ЦБ РФ (по умолчанию daily_json.js)
    :param timeout: таймаут запроса в секундах
    :return: словарь {код_валюты: курс}
    :raises ConnectionError:
        если API недоступен (ошибка сети или статус-код != 200)
    :raises ValueError:
        если ответ содержит некорректный JSON
    :raises KeyError:
        если нет ключа "Valute" или нужной валюты
    :raises TypeError:
        если типы данных в JSON не соответствуют ожидаемым
    """
    # 1. Делаем HTTP-запрос к API
    try:
        response = requests.get(url, timeout=timeout)
    except requests.exceptions.RequestException as exc:
        # Любая сетевая ошибка -> ConnectionError
        raise ConnectionError(f"Failed to connect to API: {exc}") from exc

    # 2. Проверяем статус-код
    if response.status_code != 200:
        raise ConnectionError(
            f"API returned unexpected status code: {response.status_code}"
        )

    # 3. Пытаемся разобрать JSON
    try:
        data = response.json()
    except ValueError as exc:
        # Некорректный JSON
        raise ValueError("Response contains invalid JSON") from exc

    # 4. Проверяем наличие ключа "Valute"
    if "Valute" not in data:
        raise KeyError("Key 'Valute' not found in API response")

    valute = data["Valute"]
    if not isinstance(valute, dict):
        raise TypeError("Field 'Valute' must be a dictionary")

    result: Dict[str, float] = {}

    # 5. Обрабатываем каждую запрошенную валюту
    for code in currency_codes:
        if code not in valute:
            # Валюта отсутствует в данных
            raise KeyError(f"Currency code '{code}' not found in 'Valute'")

        currency_info = valute[code]
        if not isinstance(currency_info, dict):
            raise TypeError(
                f"Currency info for '{code}' must be a dictionary"
            )

        if "Value" not in currency_info:
            raise KeyError(f"Key 'Value' not found for currency '{code}'")

        value = currency_info["Value"]
        if not isinstance(value, (int, float)):
            raise TypeError(
                "Currency value for "
                f"'{code}' must be a number, got {type(value)._name_}"
            )

        # Приводим к float на всякий случай
        result[code] = float(value)

    return result