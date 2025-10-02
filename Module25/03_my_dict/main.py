# TODO здесь писать код


class MyDict(dict):
    """
    Дочерний класс Класса dict
    """
    def get(self, key, default=0):
        """
        изменен метод get
        возвращает теперь 0 вместо None
        """
        if key in self.keys():
            return self[key]
        else:
            return default





dict_text = {"булочка": "Сосиска", "Соус": "бургер", "Кружка":"Вода"}
search_key = (input("Введите ключ который хотите найти: "))
my_dict = MyDict(dict_text)
answer = my_dict.get(search_key)
print(answer)