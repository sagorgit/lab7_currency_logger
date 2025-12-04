import unittest
from unittest.mock import patch, MagicMock

from currencies import get_currencies


class TestGetCurrencies(unittest.TestCase):
    """Тесты для функции get_currencies."""

    def test_correct_return_type_and_key(self) -> None:
        """Проверяем, что для существующей валюты возвращается float."""
        result = get_currencies(["USD"])
        self.assertIn("USD", result)
        self.assertIsInstance(result["USD"], float)

    def test_missing_currency_raises_key_error(self) -> None:
        """Неизвестный код валюты должен вызвать KeyError."""
        with self.assertRaises(KeyError):
            get_currencies(["XXX"])

    def test_connection_error_for_invalid_url(self) -> None:
        """Неверный URL должен привести к ConnectionError."""
        with self.assertRaises(ConnectionError):
            get_currencies(["USD"], url="https://invalid-url.example")

    @patch("currencies.requests.get")
    def test_invalid_json_raises_value_error(
        self,
        mock_get: MagicMock,
    ) -> None:
        """Некорректный JSON должен вызвать ValueError."""
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.side_effect = ValueError("No JSON")
        mock_get.return_value = mock_response

        with self.assertRaises(ValueError):
            get_currencies(["USD"])


if __name__ == "__main__":
    unittest.main()