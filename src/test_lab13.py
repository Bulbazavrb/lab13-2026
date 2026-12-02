"""
Модульні тести (unittest) для перевірки функції recursive_factorial.
"""

import unittest
from factorial_module import recursive_factorial


class TestRecursiveFactorialValid(unittest.TestCase):
    """Тестовий випадок для перевірки коректних вхідних даних."""

    def test_zero_factorial(self):
        """Перевірка базового випадку: 0! = 1."""
        self.assertEqual(recursive_factorial(0), 1)

    def test_one_factorial(self):
        """Перевірка базового випадку: 1! = 1."""
        self.assertEqual(recursive_factorial(1), 1)

    def test_small_positive_numbers(self):
        """Перевірка обчислення факторіалу для малих натуральних чисел."""
        self.assertEqual(recursive_factorial(2), 2)
        self.assertEqual(recursive_factorial(3), 6)
        self.assertEqual(recursive_factorial(5), 120)

    def test_larger_number(self):
        """Перевірка обчислення факторіалу для більшого числа (10! = 3628800)."""
        self.assertEqual(recursive_factorial(10), 3628800)
        self.assertTrue(recursive_factorial(7) == 5040)


class TestRecursiveFactorialErrors(unittest.TestCase):
    """Тестовий випадок для перевірки обробки винятків та невалідних даних."""

    def test_negative_number_raises_value_error(self):
        """Перевірка генерації ValueError при передачі від'ємного числа."""
        with self.assertRaises(ValueError):
            recursive_factorial(-1)
        with self.assertRaises(ValueError):
            recursive_factorial(-10)

    def test_float_number_raises_type_error(self):
        """Перевірка генерації TypeError при передачі дробового числа."""
        with self.assertRaises(TypeError):
            recursive_factorial(4.5)

    def test_string_or_bool_raises_type_error(self):
        """Перевірка генерації TypeError при передачі рядка або булевого значення."""
        with self.assertRaises(TypeError):
            recursive_factorial("5")
        with self.assertRaises(TypeError):
            recursive_factorial(True)


def suite() -> unittest.TestSuite:
    """Формує тестовий набір (TestSuite) з усіх класів тестування."""
    test_suite = unittest.TestSuite()
    loader = unittest.TestLoader()
    test_suite.addTests(loader.loadTestsFromTestCase(TestRecursiveFactorialValid))
    test_suite.addTests(loader.loadTestsFromTestCase(TestRecursiveFactorialErrors))
    return test_suite


if __name__ == "__main__":
    try:
        runner = unittest.TextTestRunner(verbosity=2)
        runner.run(suite())
    except Exception as err:
        print(f"\n[ПОМИЛКА]: {err}")
    finally:
        input("\nНатисніть Enter для виходу...")