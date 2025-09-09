# TODO здесь писать код

def tpl_sort(motorcade):
    # функция сортировки
    for i in motorcade:
        if not isinstance(i, int):
            return motorcade
    else:
        motorcade = sorted(motorcade)
        return motorcade


tpl = (6, 3, -1, 8, 4, 10, -5)

print(tpl_sort(tpl))
