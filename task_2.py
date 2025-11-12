import re
from decimal import Decimal
from typing import Callable


def generator_numbers(text: str):
    """
    Повертає генератор дійсних чисел, які у тексті мають пробіл ліворуч і праворуч.
    """
    pattern = r'(?<=\s)\d+\.\d+(?=\s)'
    for m in re.finditer(pattern, text):
        yield Decimal(m.group())


def sum_profit(text: str, func: Callable):
    """
    Використовує передану функцію-генератор для підсумовування чисел у тексті.
    """
    return sum(func(text))


# приклад використання
text = ("Загальний дохід працівника складається з декількох частин: 1000.01 як основний дохід, "
        "доповнений додатковими надходженнями 27.45 і 324.00 доларів.")
total_income = sum_profit(text, generator_numbers)
print(f"Загальний дохід: {total_income}")  # очікувано: 1351.46
