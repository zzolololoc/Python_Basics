# TODO здесь писать код
import json


def search_text(text,alphabet):
    original_hz = dict()
    for i in text:
        if i in alphabet:
            if i in original_hz:
                original_hz[i] += 1
            else:
                original_hz[i] = 1
    return original_hz


alphabet = list("абвгдеёжзийклмнопрстуфхцчшщъыьэюя -")

text = input("Введите текст: ")


original_hz = search_text(text,alphabet)
print(json.dumps(original_hz,ensure_ascii=False,indent=4))

invert_dictionary = dict()
for i in set(original_hz.values()):
    invert_dictionary[i] = [key for key,values in original_hz.items() if values == i]

print(f"\nИнвертированный словарь частот:")
for i in invert_dictionary:
    print(f"{i}:{invert_dictionary.get(i)}")


