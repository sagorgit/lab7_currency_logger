"""
Logger decorator for logging function calls.

Поддерживает два варианта handle:
1) Поток с методом write() (sys.stdout, io.StringIO)
2) logging.Logger (info(), error())

Логирует:
- INFO: старт вызова + аргументы
- INFO: успешное завершение + результат
- ERROR: тип и текст исключения, затем пробрасывает его дальше
"""

import sys
import logging
from functools import wraps
from typing import Any, Callable, TextIO, Union

# Поток (stdout, StringIO) или логгер
Handle = Union[TextIO, logging.Logger]


def _log_info(handle: Handle, message: str) -> None:
    """Log informational message to stream or Logger."""
    if isinstance(handle, logging.Logger):
        handle.info(message)
    else:
        handle.write(f"INFO: {message}\n")


def _log_error(handle: Handle, message: str) -> None:
    """Log error message to stream or Logger."""
    if isinstance(handle, logging.Logger):
        handle.error(message)
    else:
        handle.write(f"ERROR: {message}\n")


def logger(
    func: Callable[..., Any] | None = None,
    *,
    handle: Handle = sys.stdout,
) -> Callable[..., Any]:
    """
    Logger decorator with optional parameter handle.

    Можно использовать двумя способами:

    1) Без параметров (по умолчанию логируем в sys.stdout):

        @logger
        def f(x):
            return x + 1

    2) С параметром handle:

        import io
        stream = io.StringIO()

        @logger(handle=stream)
        def f(x):
            return x + 1

    :param func: исходная функция (используется при варианте @logger)
    :param handle: поток вывода (sys.stdout, io.StringIO)
                   или logging.Logger
    :return: обёрнутая функция
    """
    # Вариант @logger(handle=...)
    if func is None:
        def decorator(fn: Callable[..., Any]) -> Callable[..., Any]:
            return logger(fn, handle=handle)
        return decorator

    # Вариант @logger без параметров
    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        # Красиво собираем аргументы в строку
        args_repr = ", ".join(repr(a) for a in args)
        kwargs_repr = ", ".join(f"{k}={v!r}" for k, v in kwargs.items())

        if kwargs_repr:
            full_args = f"args=({args_repr}), kwargs={{ {kwargs_repr} }}"
        else:
            full_args = f"args=({args_repr})"

        # Старт вызова
        _log_info(handle, f"Calling {func.__name__} with {full_args}")

        try:
            result = func(*args, **kwargs)
        except Exception as exc:  # здесь ловим любые исключения специально
            exc_type = type(exc).__name__
            _log_error(
                handle,
                f"{func.__name__} raised {exc_type}: {exc}",
            )
            # Пробрасываем то же самое исключение дальше
            raise

        # Успешное завершение
        _log_info(handle, f"{func.__name__} returned {result!r}")
        return result

    return wrapper