# TODO здесь писать код
quantity = int(input("Введите кол-во чисел: "))
numbers = []


for index_1 in range(quantity):
    input_numbers = int(input("Введите число: "))
    numbers.append(input_numbers)

# Сортировка пузырьком (Bubble Sort) более сложная но смысла в этом здесь нет!
list_length = len(numbers)
# swapped = True  # Флаг для отслеживания перестановок
#
# while swapped:
#     swapped = False
#     for i in range(list_length - 1):
#         print(i)
#         if numbers[i] > numbers[i + 1]:
#             print(f"numbers[i] = {numbers[i]}, numbers[i + 1] = {numbers[i + 1]}")
#             # Меняем элементы местами
#             numbers[i], numbers[i + 1] = numbers[i + 1], numbers[i]
#             swapped = True

# этот код выполняется быстрее
for index_1 in range(len(numbers)):
    for index_2 in range(index_1 + 1, len(numbers)):
        if numbers[index_1] > numbers[index_2]:
            numbers[index_1], numbers[index_2] = numbers[index_2], numbers[index_1]


print("Отсортированный список:", numbers)
