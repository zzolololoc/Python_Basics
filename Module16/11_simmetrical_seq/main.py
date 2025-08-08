# TODO здесь писать код
a = []
b = []
quantity_numbers = int(input("Введите кол-во чисел: "))
for i in range(quantity_numbers):
    numbers = int(input(f"число {i + 1}: "))
    a.append(numbers)

for start_index in range(len(a)):
    min_idx = start_index
    max_idx = len(a) - 1
    while min_idx < max_idx and a[min_idx] == a[max_idx]:
        min_idx += 1
        max_idx -= 1
    if min_idx >= max_idx:
        for add_index in range(start_index - 1, -1, -1):
            b.append(a[add_index])
        break
else:
    for add_index in range(len(a) - 2, -1, -1):
        b.append(a[add_index])


print(f"Последовательность {a}"
      f"\nНужно прописать чисел: {len(b)}"
      f"\nСами числа: {b}")





