# TODO здесь писать код
from typing import Any, Callable, Type

def singleton(cls: Type) -> Callable:
    """
    Декоратор, превращающий класс в синглтон.
    Гарантирует, что будет существовать только один экземпляр класса.
    """
    instance: Any = None
    original_new = cls.__new__


    def wrapper(cls_, *args, **kwargs) -> Any:
        nonlocal instance
        if instance is None:
            if original_new is object.__new__:
                instance = original_new(cls_)
            else:
                instance = original_new(cls_, *args, **kwargs)
        return instance


    cls.__new__ = wrapper
    return cls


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
