# TODO здесь писать код
from typing import Callable, Any


def decorator_with_args_for_any_decorator(decorator_function: Callable) -> Callable:
    """
    Декоратор для декораторов. Позволяет любому декоратору принимать произвольные позиционные
    и именованные аргументы.

    Args:
        decorator_function (Callable): Декоратор, который нужно "прокачать" аргументами.

    Returns:
        Callable: Новый декоратор, который умеет принимать любые аргументы.
    """

    def decorator_args_wrapper(*decorator_args: Any, **decorator_kwargs: Any) -> Callable:
        """
        Обёртка, принимающая аргументы декоратора и возвращающая настоящий декоратор.
        """

        def actual_decorator(function_to_decorate: Callable) -> Callable:
            """
            Настоящий декоратор, вызывающий исходный декоратор с функцией и аргументами.
            """
            return decorator_function(function_to_decorate, *decorator_args, **decorator_kwargs)

        return actual_decorator

    return decorator_args_wrapper


@decorator_with_args_for_any_decorator
def decorated_decorator(function_to_decorate: Callable, *decorator_args: Any, **decorator_kwargs: Any) -> Callable:
    """
    Пример декоратора, который выводит переданные аргументы.

    Args:
        function_to_decorate (Callable): Функция, которую декорируем.
        *decorator_args (Any): Позиционные аргументы декоратора.
        **decorator_kwargs (Any): Именованные аргументы декоратора.

    Returns:
        Callable: Обёрнутая функция с оригинальной логикой.
    """
    print("Переданные арги и кварги в декоратор:", decorator_args, decorator_kwargs)

    def function_wrapper(*function_args: Any, **function_kwargs: Any) -> Any:
        """
        Обёртка функции, вызывающая оригинальную функцию.
        """
        return function_to_decorate(*function_args, **function_kwargs)

    return function_wrapper



@decorated_decorator(100, 'рублей', 200, 'друзей')
def decorated_function(user_name: str, score: int) -> None:
    """
    Пример декорированной функции.

    Args:
        user_name (str): Имя пользователя.
        score (int): Числовое значение.
    """
    print(f"Хейлоу, {user_name} {score}")



decorated_function("Юзер", 101)

