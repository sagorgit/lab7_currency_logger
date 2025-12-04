"""
Показывает:
- логирование get_currencies в stdout;
- работу solve_quadratic с разными уровнями логирования;
- файл-логирование в currency.log.
"""

import logging

from logger_decorator import logger
from currencies import get_currencies
from quadratic import solve_quadratic


def setup_file_logger() -> logging.Logger:
    """Create and configure a file logger for currency rates."""
    file_logger = logging.getLogger("currency_file")

    # Чтобы не добавлять хендлеры повторно при многократном запуске
    if not file_logger.handlers:
        handler = logging.FileHandler("currency.log", encoding="utf-8")
        formatter = logging.Formatter(
            "%(asctime)s | %(name)s | %(levelname)s | %(message)s"
        )
        handler.setFormatter(formatter)
        file_logger.addHandler(handler)

    file_logger.setLevel(logging.INFO)
    return file_logger


# Логгер для записи в файл
file_logger = setup_file_logger()

# Оборачиваем исходную функцию get_currencies логирующим декоратором
# Теперь logged_get_currencies будет писать логи в currency.log
logged_get_currencies = logger(handle=file_logger)(get_currencies)


def main() -> None:
    """Запускает демонстрацию работы всех частей лабораторной."""
    # 1) stdout logging для get_currencies
    print("=== 1) stdout logging: get_currencies ===")
    try:
        rates = get_currencies(["USD", "EUR"])
        print("Result from get_currencies:", rates)
    except Exception as exc:
        print("Error from get_currencies:", exc)

    # 2) Демонстрация solve_quadratic
    print("\n=== 2) logging with solve_quadratic ===")
    try:
        print("Two roots (1, -3, 2):", solve_quadratic(1.0, -3.0, 2.0))
        print("No real roots (1, 0, 1):", solve_quadratic(1.0, 0.0, 1.0))

        try:
            # Некорректные данные -> ERROR + ValueError
            solve_quadratic("abc", 2.0, 3.0)  # type: ignore[arg-type]
        except ValueError as exc:
            print("Expected ValueError for wrong types:", exc)

        try:
            # a = 0 и b = 0 -> CRITICAL + ValueError
            solve_quadratic(0.0, 0.0, 1.0)
        except ValueError as exc:
            print("Expected ValueError for a = 0 and b = 0:", exc)

    except Exception as exc:
        print("Unexpected error in solve_quadratic demo:", exc)

    # 3) File logging demo
    print("\n=== 3) file logging: currency.log ===")
    try:
        file_rates = logged_get_currencies(["USD"])
        print("Result logged to currency.log:", file_rates)
    except Exception as exc:
        print("Error in file-logged get_currencies:", exc)

    print("\nDemo finished. Open 'currency.log' to see file logs.")


if __name__ == "__main__":
    main()