# TODO здесь писать код
a = []
b = []
quantity_numbers = int(input("Введите кол-во чисел: "))
for i in range(quantity_numbers):
    numbers = int(input(f"число {i + 1}: "))
    a.append(numbers)
if a == a[::-1]:
    print("Последовательность уже симетрична")
else:
    b = []
    for i in range(len(a)):
        subsequence = a[i:]
        if subsequence == subsequence[::-1]:
            elements_to_add = a[:i]
            b = elements_to_add[::-1]
            break
    else:
        b = a[:-1][::-1]
        print(b)

    print(f"Последовательность {a}"
          f"\nНужно прописать чисел: {len(b)}"
          f"\nСами числа: {b}")





