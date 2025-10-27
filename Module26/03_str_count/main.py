from collections import OrderedDict


class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self._cache = OrderedDict()  # здесь будут храниться ключи и значения

    @property
    def cache(self):
        """
        Возвращает самый старый элемент кэша (ключ, значение).
        Подсказка: в OrderedDict первый элемент — это самый старый.
        """
        key,value = next(iter(self._cache.items()))
        return (key,value)

    @cache.setter
    def cache(self, new_elem: tuple):
        """
        Добавляет новый элемент в кэш или обновляет существующий.
        new_elem — это кортеж (key, value).
        Если ключ уже есть — нужно обновить и переместить в конец.
        Если ключ новый — добавить, а если превышен лимит — удалить самый старый.
        """
        # напиши логику добавления, обновления и удаления старого элемента
        key,value = new_elem
        if key in self._cache:
            self._cache[key] = value
            self._cache.move_to_end(key)
        elif key not in self._cache:
            self._cache[key] = value
            if len(self._cache) > self.capacity:
                self._cache.popitem(last=False)


    def get(self, key):
        """
        Возвращает значение по ключу.
        Если ключ найден — перемещает его в конец (обновляет "свежесть").
        Если нет — возвращает None.
        """
        # напиши логику получения значения и обновления порядка
        if key in self._cache:
            self._cache.move_to_end(key)
            return self._cache[key]
        elif key not in self._cache:
            return None

    def print_cache(self):
        """
        Печатает текущее состояние кэша в порядке "от старого к новому".
        """
        print("LRU Cache:")
        # здесь пройдись по self._cache.items() и выведи ключ и значение
        for key, value in self._cache.items():
            print(f"{key}: {value}")
        pass
