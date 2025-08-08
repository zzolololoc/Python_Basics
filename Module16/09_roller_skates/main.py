# TODO здесь писать код


def quantity_rollers():
    roller_sizes = []
    pair_rollers = int(input("Введите кол-во пар роликов: "))
    for i in range(pair_rollers):
        sizes = int(input(f"Размер пары {i + 1}:"))
        roller_sizes.append(sizes)

    return roller_sizes


def quantity_peoples():
    people_sizes = []
    pair_people = int(input("Введите кол-во человек: "))
    for idx in range(pair_people):
        sizes_people = int(input(f"Размер ноги человека {idx + 1}:"))
        people_sizes.append(sizes_people)

    return people_sizes


def number_suitable():
    roller_size = quantity_rollers()
    people_size = quantity_peoples()
    roller_size_copy = roller_size.copy()
    people_size_copy = people_size.copy()
    count = 0
    for size in roller_size:
        for size_people in people_size_copy:
            if size_people == size:
                count += 1
                roller_size_copy.remove(size)
                people_size_copy.remove(size_people)
    return count


print(number_suitable())

