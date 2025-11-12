def caching_fibonacci():
    """
    Створює замикання з кешем для чисел Фібоначчі і повертає функцію fibonacci.
    """
    cache = {}  # кеш результатів {n: Fn}

    def fibonacci(n):
        # якщо n <= 0 — повернути 0
        if n <= 0:
            return 0
        # якщо n == 1 — повернути 1
        elif n == 1:
            return 1
        # якщо значення для n вже в кеші - повернути його
        elif n in cache:
            return cache[n]
        # інакше, обчислити Fn рекурсивно, зберегти в кеш і повернути
        else:
            cache[n] = fibonacci(n - 1) + fibonacci(n - 2)
            return cache[n]

    return fibonacci


# приклад використання
fib = caching_fibonacci()
print(fib(10))  # Виведе 55
print(fib(15))  # Виведе 610
