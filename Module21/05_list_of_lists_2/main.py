nice_list = [1, 2, [3, 4], [[5, 6, 7], [8, 9, 10]],
             [[11, 12, 13], [14, 15], [16, 17, 18]]]

# TODO здесь писать код

def rekurs(*args):
    total = []
    for value in args:
        if isinstance(value, (list, tuple)):
            result = rekurs(*value)
            total.extend(result)
        elif isinstance(value, dict):
            total.extend(rekurs(*value.values()))
        elif isinstance(value, int):
            total.append(value)
    return total

print(rekurs(nice_list))