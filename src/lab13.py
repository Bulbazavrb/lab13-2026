"""
Лабораторна робота № 13: Написання тестів з використанням unittest
Варіант 12: Рекурсивне обчислення факторіалу числа
"""


def recursive_factorial(n: int) -> int:
    """
    Обчислює факторіал невід'ємного цілого числа n рекурсивно.

    Args:
        n: Ціле невід'ємне число (n >= 0).

    Returns:
        Факторіал числа n (n!).

    Raises:
        TypeError: Якщо n не є цілим числом (або є bool).
        ValueError: Якщо n < 0.
    """
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError("Аргумент n повинен бути цілим числом (int).")
    if n < 0:
        raise ValueError("Факторіал не визначений для від'ємних чисел.")
    if n in (0, 1):
        return 1
    return n * recursive_factorial(n - 1)


if __name__ == "__main__":
    try:
        print("Демонстрація роботи функції recursive_factorial:")
        for num in (0, 1, 5, 10):
            print(f"  {num}! = {recursive_factorial(num)}")
    except Exception as err:
        print(f"\n[ПОМИЛКА]: {err}")
    finally:
        input("\nНатисніть Enter для виходу...")