# TODO здесь писать код

def create_dict(word):
    char_counts = {}
    for i in word:
        if i in char_counts:
            char_counts[i] += 1
        else:
            char_counts[i] = 1
    return char_counts


def check_palindrom(word):
    char_counts = create_dict(word)

    odd_count = 0
    for count in char_counts.values():
        if count % 2 != 0:
            odd_count += 1

    length = len(word)

    if length % 2 == 0:
        if odd_count == 0:
            print("Можно сделать палиндромом!")
        else:
            print("Нельзя сделать палиндромом.")
    else:
        if odd_count == 1:
            print("Можно сделать палиндромом!")
        else:
            print("Нельзя сделать палиндромом.")


word = input("Введите слово: ")
if word == word[::-1]:
    print("Слово уже палиндром!")
else:
    check_palindrom(word)

