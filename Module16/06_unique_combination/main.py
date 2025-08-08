# TODO здесь писать код
import random


def merged(list_1, list_2):
    for num_2 in range(len(list_2)):
        if list_2[num_2] not in list_1:
            list_1.append(list_2[num_2])

    return list_1


def sort(numbers):
    for index_1 in range(len(numbers)):
        for index_2 in range(index_1 + 1, len(numbers)):
            if numbers[index_1] > numbers[index_2]:
                numbers[index_1], numbers[index_2] = numbers[index_2], numbers[index_1]

    return numbers


def random_numbers():
    quantity = int(input("Введите кол-во чисел: "))
    created_list = []
    for _ in range(quantity):
        created_list.append(random.randint(-100, 100))
    return created_list


# Здесь я использую конкретно функцию для использования рандомных чисел,в кол-во которое выберет пользователь
list_1 = random_numbers()
# здесь я решил использовать генератор (побаловаться немного)
list_2 = [random.randint(-100, 100) for _ in range(10)]

merged(list_1, list_2)
print(sort(list_1))
