# TODO здесь писать код


class MyDict(dict):
    """
    Дочерний класс Класса dict
    """
    def get(self, key, default=0):
        return super().get(key, default)





dict_text = {"булочка": "Сосиска", "Соус": "бургер", "Кружка":"Вода"}
search_key = (input("Введите ключ который хотите найти: "))
my_dict = MyDict(dict_text)
answer = my_dict.get(search_key)
print(answer)