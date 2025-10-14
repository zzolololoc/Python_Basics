# TODO здесь писать код
from typing import Optional, Any
class Node:
    def __init__(self, data: Any) -> None:
        self._data: Any = data
        self._next: Optional[Node, None] = None


    def get_data(self) -> Any:
        return self._data


    def set_data(self, data) -> None:
        self._data = data


    def get_next(self) -> Any:
        return self._next


    def set_next(self, next) -> None:
        self._next = next


class LinkedList:
    def __init__(self):
        """Инициализирует пустой список"""
        self._head = None
        self.current = None
        self.previous = None

    def __iter__(self) -> Optional[Node]:
        """Итератор по элементам списка"""
        self.current = self._head
        while self.current is not None:
            yield self.current
            self.current = self.current.get_next()

    def append(self, data) -> None:
        """Добавляет новый элемент в конец списка"""
        new_node = Node(data)
        if self._head is None:
            self._head = new_node
            return
        else:
            self.current = self._head
            while self.current.get_next() is not None:
                self.current = self.current.get_next()
            self.current.set_next(new_node)

    def remove(self, index) -> None:
        """Удаляет элемент по индексу"""
        if self._head is None:
            return

        elif index == 0:
            self._head = self._head.get_next()
            return

        current = self._head
        previous = None
        count = 0

        while current is not None:
            if count == index:
                previous.set_next(current.get_next())
                return
            previous = current
            current = current.get_next()
            count += 1

    def get(self, index: int) -> Optional[Node]:
        """Геттер возвращает значение по индексу если он есть"""
        current = self._head
        count = 0
        while current is not None:
            if count == index:
                return current.get_data()
            current = current.get_next()
            count += 1
        return None


    # def __str__(self):
    #     elements = []
    #     self.current = self._head
    #     while self.current is not None:
    #         value = self.current.get_data()
    #         elements.str.append(str(value))
    #         self.current = self.current.get_next()
    #     if elements is None:
    #         return "[]"
    #     else:
    #         joined = (" ".join(elements))
    #         return "[" + joined + "]"

    def __str__(self) -> str:
        """Возвращает str списка"""
        current = self._head
        result = "["
        while current is not None:
            result += str(current.get_data())
            if current.get_next() is not None:
                result += " "
            current = current.get_next()

        result += "]"
        return result

    def get_head(self) -> Node:
        return self._head

    def set_head(self, data) -> None:
        self._head = data


my_list = LinkedList()
my_list.append(10)
my_list.append(20)
my_list.append(30)
print('Текущий список:', my_list)
print('Получение третьего элемента:', my_list.get(2))
print('Удаление второго элемента.')
my_list.remove(1)
print('Новый список:', my_list)