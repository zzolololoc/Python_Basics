# TODO здесь писать код
phone_book = {}


def add_contact(phone_book_add):
    """
    функция добавления контактов
    :param phone_book_add:
    :return:
    """
    fam_nam = tuple(input("Введите имя и фамилию нового контакта (через пробел): ").split())
    phone_number = int(input("Введите номер телефона: "))
    temp = {fam_nam: phone_number}
    phone_book_add.update(temp)
    return phone_book_add


def search_contact(phone_book_search):
    """
    Функция для поиска контаков
    :param phone_book_search:
    :return:
    """
    family_search = input("Введите фамилию для поиска: ").lower()
    for key, values in phone_book_search.items():
        if key[1].lower() == family_search or key[0].lower() == family_search:
            print(key[0],key[1],values)


def main(_phone_book):
    """
    Просто мейн меню
    :param _phone_book:
    :return:
    """
    print(f"Текущий словарь контактов: {_phone_book}")
    print("Введите номер действия: "
          "\n1. Добавить контакт "
          "\n2. Найти человека ")
    answer = input("")
    if answer == "1":
        add_contact(_phone_book)
    elif answer == "2":
        search_contact(_phone_book)
    else:
        print("Неверный номер действия!")


while True:
    main(phone_book)