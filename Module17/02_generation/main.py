# TODO здесь писать код

# len_list = int(input("Введите длину списка: "))
#вообще я вот так решил изначально,но потом перечитал задание и сделал как ниже
# for idx,numbers in enumerate(list_numbers):
#     if idx % 2 == 0:
#         list_numbers[idx] = list_numbers[1]
#     else:
#         list_numbers[idx] = list_numbers[idx] % 5



print([1 if dildo % 2 == 0 else dildo % 5 for dildo in range(int(input("Введите длину списка: ")))])