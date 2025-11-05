import re
# TODO здесь писать код

number_user = ['9999999999', '999999-999', '99999x9999', '8999999777', '99999999999']

def check_number(_number):
    """
    Функция которая проверяет номер на условие
    :param _number:
    :return: True or False
    """
    if len(_number) == 10:
        if re.match("[8,9]\\d{9}", _number):
            return True
        else:
            return False

def main():
    for index, number in enumerate(number_user):
        if check_number(number):
            print(f"{index + 1} номер: все в порядке")
        else:
            print(f"{index + 1} номер: не все в порядке")


if __name__ == '__main__':
    main()