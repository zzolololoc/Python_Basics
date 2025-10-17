# TODO здесь писать код
from typing import Optional, Any
class Node:
    def __init__(self, data: Any) -> None:
        self.data: Any = data
        self.next: Optional[Node, None] = None


class LinkedList:
    def __init__(self):
        """Инициализирует пустой список"""
        self._head = None

    def __iter__(self) -> Optional[Node]:
        """Итератор по элементам списка"""
        current = self._head
        while current is not None:
            yield current
            current = current.get_next()

    def append(self, data) -> None:
        """Добавляет новый элемент в конец списка"""
        new_node = Node(data)
        if self._head is None:
            self._head = new_node
            return

        current = self._head
        while current.next is not None:
            current = current.next
        current.next = new_node

    def remove(self, index) -> None:
        """Удаляет элемент по индексу"""
        if self._head is None:
            return

        elif index == 0:
            self._head = self._head.next
            return

        current = self._head
        previous = None
        count = 0

        while current is not None:
            if count == index:
                assert previous is not None
                previous.next = current.next
                return
            previous = current
            current = current.next
            count += 1

    def get(self, index: int) -> Optional[Any]:
        """Геттер возвращает значение по индексу если он есть"""
        current = self._head
        count = 0
        while current is not None:
            if count == index:
                return current.data
            current = current.next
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
        elements = []
        while current is not None:
            elements.append(str(current.data))
            current = current.next
        return "[" + " ".join(elements) + "]"


    def get_head(self) -> Optional[Node]:
        """Получает голову списка (геттер)"""
        return self._head

    def set_head(self, data) -> None:
        """Устанавливает голосу списка (сеттер)"""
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
#