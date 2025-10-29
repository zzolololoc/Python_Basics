# TODO здесь писать код
import time
from functools import wraps, update_wrapper


class LoggerDecorator:
    """Класс-декоратор для логирования вызова функции, аргументов, результата и времени выполнения."""

    def __init__(self, func):
        self.func = func
        update_wrapper(self, func)

    def __call__(self, *args, **kwargs):
        """Вызывает функцию с логированием аргументов и времени выполнения."""
        print(f"Вызов функции {self.func.__name__}")
        print(f"Аргументы: {args}, {kwargs}")

        start_time = time.time()
        result = self.func(*args, **kwargs)
        end_time = time.time()
        execution_time = end_time - start_time

        print(f"Результат: {result}")
        print(f"Время выполнения: {execution_time:.5f} секунд\n")

        return result


@LoggerDecorator
def complex_algorithm(first_number: int, second_number: int) -> int:
    """
    Выполняет «сложный» алгоритм, суммируя пары чисел.

    :param first_number: первый параметр диапазона
    :param second_number: второй параметр диапазона
    :return: сумма комбинаций чисел
    """
    total_result = 0
    for first_index in range(first_number):
        for second_index in range(second_number):
            total_result += first_index + second_index
    return total_result


if __name__ == "__main__":
    algorithm_result = complex_algorithm(10, 50)

    print(complex_algorithm.__name__)
    print(complex_algorithm.__doc__)