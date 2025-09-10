# TODO здесь писать код


def crypto(text):
    return is_prime(text)


def is_prime(text):
    simple_list = []
    for index, value in enumerate(text):
        if index <= 1:
            continue  # 0 и 1 не являются простыми
        is_simple = True
        for i in range(2, index):
            if index % i == 0:
                is_simple = False
                break
        if is_simple:
            simple_list.append(value)

    return simple_list


print(crypto('О Дивный Новый мир!'))