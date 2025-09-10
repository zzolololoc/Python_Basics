# TODO здесь писать код

original_list = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]


def tuples_divide(orig_list):
    original_list_tuple = [(orig_list[i], orig_list[i + 1])
                           for i in range(0,len(orig_list), 2)]
    return original_list_tuple


print(tuples_divide(original_list))