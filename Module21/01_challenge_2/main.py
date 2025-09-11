# TODO здесь писать код


def subsequence(num):
    if num <= 0:
        return
    subsequence(num - 1)
    print(num)


num_input = int(input("Введите число: "))

subsequence(num_input)