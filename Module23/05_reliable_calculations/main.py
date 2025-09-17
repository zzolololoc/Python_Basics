
# TODO здесь писать код

def main():
    try:
        while True:
            number = int(input("Введите число: "))
            if number <= 0:
                raise ValueError
            number = number ** 2
            print(number)
    except ValueError:
        print("Ошибка: число не может быть меньше или равно нулю!")
    except TypeError:
        print("Ошибка: Вместо числа введена строка!")
    except SyntaxError:
        print("Ошибка: Число должно быть целым а не вещественным!")
    except Exception:
        print("Неожиданная ошибка")

main()