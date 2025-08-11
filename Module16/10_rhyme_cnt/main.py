# TODO здесь писать код

# people_list = []
# people_quantity = int(input("Введите кол-во людей: "))
#
# for idx in range(people_quantity):
#     people_list.append(idx + 1)
# people_delete = int(input("какое число будет выбывать?: "))
#
# for _ in range(len(people_list)):
#     idx_start = int(input("начинать счёт с номера: "))
#
#     num_delete = people_delete % len(people_list)
#     print(f"Выбывает число: {((idx_start - 1 + num_delete))}")
#
#     people_list.remove((idx_start - 1 + num_delete))
#     print(f"Текущий круг людей: {people_list}")
#
#     if len(people_list) == 1:
#         for people in people_list:
#             print(f"\nОстался человек под номером {people}")
#         break
#

people_list = []
people_quantity = int(input("Введите кол-во людей: "))
people_delete = int(input("Какое число в считалке?: "))
print(f"Значит выбывает каждый {people_delete} человек")
index = 0

for idx in range(people_quantity):
    people_list.append(idx + 1)

while len(people_list) > 1:
    print(f"Текущий круг людей: {people_list}")
    num_delete = (index + people_delete - 1) % len(people_list)
    print(f"Начало счёта с номера: {people_list[index]}")
    print(f"Выбывает число: {people_list[num_delete]}")
    people_list.remove(people_list[num_delete])
    index = num_delete % len(people_list)

for i in people_list:
    print(f"Оставшееся число: {i}")