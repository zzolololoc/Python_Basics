# TODO здесь писать код
def synonyms_dict():
    number_pairs = int(input("Введите количество пар слов: "))
    dictionary_synonyms = dict()
    for i in range(number_pairs):
        pairs = input(f"{i + 1} пара: ").lower().split(" - ")
        key,value = pairs
        dictionary_synonyms[key] = value
        dictionary_synonyms[value] = key
    return dictionary_synonyms


def seacrh_synonyms(dictionary_syn):
    while True:
        word = input("для выхода введите - выход"
                     "\nВведите слово: ").lower()
        if word == "выход":
            break
        elif word in dictionary_syn.keys():
            print(f"Синоним {dictionary_syn.get(word)}")
        elif word in dictionary_syn.values():
            print(f"Синоним {dictionary_syn.get(word)}")
        else:
            print("Такого слова в словаре нет.")


dictionary_synonyms = synonyms_dict()
seacrh_synonyms(dictionary_synonyms)







