import io
import unittest

from logger_decorator import logger
from currencies import get_currencies


class TestLoggerSimpleFunction(unittest.TestCase):
    """Тесты логгера с простой функцией и StringIO."""

    def setUp(self) -> None:
        # Поток для логирования вместо sys.stdout
        self.stream = io.StringIO()

        @logger(handle=self.stream)
        def multiply(x: int, y: int) -> int:
            """Return product of two integers."""
            return x * y

        self.multiply = multiply

    def test_logging_success(self) -> None:
        """Проверяем, что INFO-логи пишутся при успешном выполнении."""
        result = self.multiply(2, 3)
        self.assertEqual(result, 6)

        logs = self.stream.getvalue()
        # Должно быть два INFO-сообщения: старт и завершение
        self.assertIn("INFO:", logs)
        self.assertIn("Calling multiply", logs)
        self.assertIn("returned 6", logs)

    def test_logging_error(self) -> None:
        """Проверяем, что ERROR пишется и исключение пробрасывается."""
        @logger(handle=self.stream)
        def divide(x: int, y: int) -> float:
            return x / y

        with self.assertRaises(ZeroDivisionError):
            divide(1, 0)

        logs = self.stream.getvalue()
        self.assertIn("ERROR:", logs)
        self.assertIn("divide raised ZeroDivisionError", logs)


class TestLoggerWithGetCurrencies(unittest.TestCase):
    """
    Тестируем поведение логгера при ошибке в get_currencies,
    используя StringIO как поток.
    """

    def setUp(self) -> None:
        self.stream = io.StringIO()

        # Оборачиваем вызов get_currencies в ещё один logger,
        # чтобы логировать именно в self.stream.
        @logger(handle=self.stream)
        def wrapped() -> None:
            # URL заведомо неверный, чтобы получить ConnectionError
            get_currencies(["USD"], url="https://invalid-url.example")

        self.wrapped = wrapped

    def test_logging_error_from_get_currencies(self) -> None:
        """Проверяем, что ошибка соединения логируется как ERROR."""
        with self.assertRaises(ConnectionError):
            self.wrapped()

        logs = self.stream.getvalue()
        self.assertIn("ERROR:", logs)
        self.assertIn("ConnectionError", logs)


if __name__ == "__main__":
    unittest.main()