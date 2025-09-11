# TODO здесь писать код


def quik_sort(_numbers):
    if len(_numbers) <= 1:
        return _numbers

    supporting = _numbers.pop()
    more = []
    less = []
    for number in _numbers:
        if number <= supporting:
            less.append(number)
        else:
            more.append(number)
    return quik_sort(less) + [supporting] + quik_sort(more)


numbers = [4, 9, 2, 7, 5]

print(quik_sort(numbers))