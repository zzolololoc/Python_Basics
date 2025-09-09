# TODO здесь писать код


def analyze_arrays(array_1,array_2,array_3):
    array_list = []
    no_array_list = []
    for i in array_1:
        if i in array_2 and i in array_3:
            array_list.append(i)
        if i not in array_2 and i not in array_3:
            no_array_list.append(i)
    return array_list,no_array_list


def analize_arrays_set(array_1, array_2, array_3):
    array_1 = set(array_1)
    array_2 = set(array_2)
    array_3 = set(array_3)

    array_list_1 = array_1.intersection(array_2,array_3)
    no_array_list_1 = array_1.difference(array_2,array_3)
    return array_list_1,no_array_list_1


array_1 = [1, 5, 10, 20, 40, 80, 100]
array_2 = [6, 7, 20, 80, 100]
array_3 = [3, 4, 15, 20, 30, 70, 80, 120]


array_list_1,no_array_list_1 = analize_arrays_set(array_1, array_2, array_3)
array_list,no_array_list = analyze_arrays(array_1,array_2,array_3)


print(f"Решение без множеств: {" ".join(str(x) for x in array_list)}")
print(f"Решение с множествами: {" ".join(str(x) for x in array_list_1)}")
print(f"Решение без множеств: {" ".join(str(x) for x in no_array_list)}")
print(f"Решение с множествами: {" ".join(str(x) for x in no_array_list_1)}")
