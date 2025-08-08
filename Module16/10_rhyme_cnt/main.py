# TODO здесь писать код

people_list = []
people_quantity = int(input("Введите кол-во людей: "))

for idx in range(people_quantity):
    people_list.append(idx + 1)
random_delete_input = int(input("какое каждое число будет выбывать?: "))

for _ in range(len(people_list)):
    idx_start = int(input("начинать счёт с номера: "))

    num_delete = random_delete_input % len(people_list)
    print(f"Выбывает число: {((idx_start - 1 + num_delete))}")

    people_list.remove((idx_start - 1 + num_delete))
    print(f"Текущий круг людей: {people_list}")

    if len(people_list) == 1:
        for people in people_list:
            print(f"\nОстался человек под номером {people}")
        break

