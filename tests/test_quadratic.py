import unittest

from quadratic import solve_quadratic


class TestSolveQuadratic(unittest.TestCase):
    """Тесты для функции solve_quadratic."""

    def test_two_roots(self) -> None:
        """
        Для уравнения x^2 - 3x + 2 = 0
        корни: x1 = 1, x2 = 2.
        """
        roots = solve_quadratic(1, -3, 2)
        self.assertEqual(len(roots), 2)
        self.assertAlmostEqual(roots[0], 2.0)
        self.assertAlmostEqual(roots[1], 1.0)

    def test_one_root(self) -> None:
        """
        Для уравнения x^2 + 2x + 1 = 0
        дискриминант = 0, один корень x = -1.
        """
        roots = solve_quadratic(1, 2, 1)
        self.assertEqual(len(roots), 1)
        self.assertAlmostEqual(roots[0], -1.0)

    def test_negative_discriminant(self) -> None:
        """При D < 0 должны получить пустой кортеж."""
        roots = solve_quadratic(1, 0, 2)
        self.assertEqual(roots, ())

    def test_invalid_type_raises_value_error(self) -> None:
        """Строка вместо числа должна вызвать ValueError."""
        with self.assertRaises(ValueError):
            solve_quadratic("abc", 2, 3)  # type: ignore[arg-type]

    def test_a_and_b_zero_raises_value_error(self) -> None:
        """Ситуация a = 0 и b = 0 считается невозможной и даёт ValueError."""
        with self.assertRaises(ValueError):
            solve_quadratic(0, 0, 1)


if __name__ == "__main__":
    unittest.main()