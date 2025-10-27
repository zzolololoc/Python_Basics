# TODO здесь писать код
from typing import Any, Callable, Type

def singleton(cls: Type) -> Callable:
    """
    Декоратор, превращающий класс в синглтон.
    Гарантирует, что будет существовать только один экземпляр класса.
    """
    instance: Any = None

    def wrapper(*args, **kwargs) -> Any:
        nonlocal instance
        if instance is None:
            instance = cls(*args, **kwargs)
        return instance

    return wrapper


@singleton
class Example:
    """Пример класса для демонстрации работы синглтона."""
    def __init__(self) -> None:
        """Инициализация экземпляра Example."""
        self.value = 42



first_instance = Example()
second_instance = Example()

print(id(first_instance))
print(id(second_instance))
print(first_instance is second_instance)
