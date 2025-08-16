# TODO здесь писать код
text = input("Введите текст: ")
if text.count("h") < 2:
    print("Ошибка,кол-во букв h должно быть минимум 2!")
else:
    one = text.index("h")
    two = text.rindex("h")
    text_copy = text[two - 1:one:-1]
    print(f"Развёрнутая последовательность между первым и последним h: {text_copy}")