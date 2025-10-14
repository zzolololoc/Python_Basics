# TODO здесь писать код
from logging import exception


class Iter:
    """
    Класс для вычисления последовательности от 1 до N чисел во 2 степени.
    """
    def __init__(self, num: int) -> None:
        """
        Принимает в себя num(который ввел пользователь).
        Создает переменную data, которая является пустым списком.
        :param num:
        """
        self.num = num
        self.data = []


    def __iter__(self):
        """
        итератор с счетчиком.
        :return: self(себя)
        """
        self.counter = 0
        return self


    def __next__(self):
        """
        метод класса, который считает последовательность чисел от 1 до Num во 2 степени.
        :return: str(красивый вывод)
        """
        self.counter += 1
        if self.counter <= self.num:
            self.data.append(self.counter ** 2)
            return str(f"{self.counter} ** 2 = {self.counter ** 2}")
        else:
            raise StopIteration()


def gen(num: int) -> list:
    """
    функция, которая содержит в себе генератор чисел от 1 до N и выводит все во 2 степень.
    :param num: Число, которое ввел пользователь.
    :return: answer, который является списком.
    """
    answer = [print(f"{_value} ** 2 = {_value ** 2}") for _value in range(1, num + 1)]
    return answer




def main() -> None:
    """
    делает запрос у пользователя для переменной number.
    :return: None
    """
    try:
        while True:
            number = int(input("Введите число: "))
            if isinstance(number, int):
                break
            else:
                print("Введите корректное число!")

        _itterator = Iter(number)

        for value in _itterator:
            print(value)
        print()

        gen(number)

        print()

        [print(f"{_value} ** 2 = {_value ** 2}") for _value in range(1, number + 1)]
    except TypeError:
        print("Вы должны ввести int")
        main()
    except ValueError:
        print("Вы должны ввести int")
        main()
    except exception:
        print("непредвиденная ошибка")
        main()


if __name__ == "__main__":
    main()
