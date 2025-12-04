"""
Demonstration function: solve_quadratic.

Решает квадратное уравнение a*x^2 + b*x + c = 0
и логирует разные ситуации с помощью logging.Logger:

- INFO: старт и успешное завершение (делает декоратор @logger)
- WARNING: дискриминант < 0 (нет действительных корней)
- ERROR: некорректные типы коэффициентов
- CRITICAL: невозможная ситуация (a = 0 и b = 0)
"""

import logging
from typing import Tuple

from logger_decorator import logger

# Создаём логгер для квадратных уравнений
quadratic_logger = logging.getLogger("quadratic_demo")

# Настраиваем простой обработчик, чтобы сообщения было видно в консоли
if not quadratic_logger.handlers:
    handler = logging.StreamHandler()
    formatter = logging.Formatter("%(levelname)s: %(message)s")
    handler.setFormatter(formatter)
    quadratic_logger.addHandler(handler)

quadratic_logger.setLevel(logging.INFO)


@logger(handle=quadratic_logger)
def solve_quadratic(a: float, b: float, c: float) -> Tuple[float, ...]:
    """
    Решить квадратное уравнение a*x^2 + b*x + c = 0.

    :param a: коэффициент при x^2
    :param b: коэффициент при x
    :param c: свободный член
    :return: кортеж действительных корней (0, 1 или 2 корня)
    :raises ValueError:
        - если коэффициенты имеют некорректный тип;
        - если a = 0 и b = 0 (это не уравнение).
    """
    # 1. Проверяем типы коэффициентов
    for name, value in (("a", a), ("b", b), ("c", c)):
        if not isinstance(value, (int, float)):
            quadratic_logger.error(
                "Coefficient %s has invalid type %s",
                name,
                type(value).__name__,
            )
            raise ValueError(f"Coefficient {name} must be a number")

    # 2. Особый случай: a = 0 и b = 0 -> это не уравнение
    if a == 0 and b == 0:
        quadratic_logger.critical(
            "Both a and b are zero — not a valid equation."
        )
        raise ValueError("Not a valid equation: a and b cannot both be zero")

    # 3. Линейный случай: a = 0, но b != 0
    if a == 0:
        x = -c / b
        return (float(x),)

    # 4. Считаем дискриминант
    d = b ** 2 - 4 * a * c

    if d < 0:
        # Нет действительных корней
        quadratic_logger.warning(
            "Discriminant is negative (D = %s). No real roots.",
            d,
        )
        return ()

    if d == 0:
        # Один корень
        x = -b / (2 * a)
        return (float(x),)

    # D > 0: два действительных корня
    sqrt_d = d ** 0.5
    x1 = (-b + sqrt_d) / (2 * a)
    x2 = (-b - sqrt_d) / (2 * a)
    return (float(x1), float(x2))