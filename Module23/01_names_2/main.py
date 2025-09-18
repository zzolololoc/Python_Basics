import os.path


# TODO здесь писать код


def sort_people(file):
    _total_symbol = 0
    error_list = []
    with open(file,"r",encoding="UTF-8") as _data:
        data_list = _data.read().split("\n")
        for idx, people in enumerate(data_list, start=1):
            if len(people) < 3:
                error_list.append(f"Ошибка: менее трех символов в строке {idx}")
            else:
                _total_symbol += len(people)
    with open("error.txt", "w+", encoding="UTF-8") as error:
        error.write("\n".join(error_list))
    return _total_symbol


def create_people_txt():
    with open("people.txt", "w+", encoding="UTF-8") as data:
        people_list = []
        count_people = int(input("Введите кол-во людей: "))
        for _ in range(count_people):
            people_list.append(input("Введите имя человека: "))
        data.write("\n".join(people_list))



try:
    total_sum = sort_people("people.txt")


except FileNotFoundError:
    print("Ошибка: Файла people.txt не существует!"
          "\nСоздаем файл...")
    create_people_txt()
    total_sum = sort_people("people.txt")


if os.path.exists("error.txt"):
    with open("error.txt", "r", encoding="UTF-8") as error:
        data = error.read().split("\n")
        for line in data:
            print(line)

print(f"Общее количество символов: {total_sum}")