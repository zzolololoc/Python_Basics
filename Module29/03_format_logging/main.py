# TODO здесь писать код
import time
from datetime import datetime
from typing import Any, Callable
import functools


def log_methods(fmt: str) -> Callable:
    """
    Декоратор класса, который логирует все методы (кроме магических)
    fmt: строка формата даты-времени для вывода
    """

    def decorator(cls: type) -> type:
        """
        Оборачивает методы класса в логирующие функции
        """

        def make_wrapper(func: Callable, method_name: str) -> Callable:
            """
            Фабрика обёрток для метода
            """
            @functools.wraps(func)
            def wrapper(*args, **kwargs) -> Any:
                fmt_ready = fmt.replace("b", "%b").replace("d", "%d").replace("Y", "%Y") \
                    .replace("H", "%H").replace("M", "%M").replace("S", "%S")
                start_time = time.perf_counter()
                now_str = datetime.now().strftime(fmt_ready)
                print(f"Запускается '{cls.__name__}.{method_name}'. Дата и время запуска: {now_str}.")

                result = func(*args, **kwargs)

                elapsed = time.perf_counter() - start_time
                print(f"Завершение '{cls.__name__}.{method_name}', время работы = {elapsed:.3f} s.")
                return result

            return wrapper

        for name, attr in cls.__dict__.items():
            if name.startswith("__") and name.endswith("__"):
                continue


            if isinstance(attr, staticmethod):
                original_func = attr.__func__
                setattr(cls, name, staticmethod(make_wrapper(original_func, name)))
                continue


            if isinstance(attr, classmethod):
                original_func = attr.__func__
                setattr(cls, name, classmethod(make_wrapper(original_func, name)))
                continue


            if callable(attr):
                setattr(cls, name, make_wrapper(attr, name))

        return cls

    return decorator


@log_methods("b d Y — H:M:S")
class BaseModel:
    """
    Базовый класс модели с приватными атрибутами и методами.
    """

    def __init__(self, value: int) -> None:
        """Инициализация приватного атрибута."""
        self._value: int = value

    @property
    def value(self) -> int:
        """Геттер для приватного атрибута _value"""
        return self._value

    @value.setter
    def value(self, new_value: int) -> None:
        """Сеттер для приватного атрибута _value"""
        self._value = new_value

    def increment_value(self, amount: int) -> None:
        """Увеличение значения на amount"""
        self._value += amount

    @staticmethod
    def static_method_example() -> None:
        """Пример статического метода"""
        print("Вызов статического метода.")

    @classmethod
    def class_method_example(cls) -> None:
        """Пример метода класса"""
        print(f"Вызов метода класса {cls.__name__}")


@log_methods("b d Y — H:M:S")
class DerivedModel(BaseModel):
    """
    Наследник BaseModel с дополнительными методами.
    """

    def multiply_value(self, factor: int) -> None:
        """Умножение значения на factor"""
        self._value *= factor

    def reset_value(self) -> None:
        """Сброс значения на 0"""
        self._value = 0


if __name__ == "__main__":

    model = DerivedModel(10)


    model.increment_value(5)
    print(f"Текущее значение: {model.value}")

    model.static_method_example()
    model.class_method_example()


    model.multiply_value(3)
    print(f"Текущее значение после умножения: {model.value}")

    model.reset_value()
    print(f"Текущее значение после сброса: {model.value}")


