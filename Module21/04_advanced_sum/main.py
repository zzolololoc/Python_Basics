# TODO здесь писать код


def sum_func(*args):
    total = 0
    for value in args:
        if isinstance(value, int):
            print(f"добавили {value} int ")
            total += value
        elif isinstance(value, (list, tuple)):
            total += sum_func(*value)
    return total


print(sum_func([[1, 2, [3]], [1], 3]))

