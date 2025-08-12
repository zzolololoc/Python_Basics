# TODO здесь писать код
word = input("Введите слово: ")
word_copy = word[::-1]
if word.lower() == word_copy.lower():
    print("Слово является палиндромом")
else:
    print("Слово не является палиндромом")

