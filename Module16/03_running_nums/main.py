# TODO здесь писать код
number = int(input("сдвиг: "))
count = 0

original_list = [1, 2, 3, 4, 5]
original_list_copy = original_list.copy()
shift_list = []

for idx, value in enumerate(original_list):
    count += 1
    print(f"итерация номер: {idx},ориг лист копи:  {original_list_copy}")
    if count < number:
        shift_list.append(value)
        original_list_copy.remove(value)


original_list_copy.extend(shift_list)

print(f"Сдвинутый список: {original_list_copy}")


# for i in range(number):
#     original_list.insert(0, original_list.pop(len(original_list) - 1))
#     print(original_list)