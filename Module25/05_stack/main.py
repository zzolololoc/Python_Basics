# TODO здесь писать код
class Stack:

    def add_item(self, item):
        value,key = item
        return [value], key


class TaskManager:
    def __init__(self):
        self.stack = Stack()
        self.items = {}
    def new_task(self, item):
        value, key = self.stack.add_item(item)
        if key not in self.items:
            self.items[key] = []
        self.items[key].extend(value)

    def __str__(self):
        key_sorted = sorted(self.items)
        result = []
        for key in key_sorted:
            result.append(f"{key}: {', '.join(self.items[key])}")
        return "\n".join(result)


manager = TaskManager()
manager.new_task(("сделать уборку", 4))
manager.new_task(("помыть посуду", 4))
manager.new_task(("отдохнуть", 1))
manager.new_task(("поесть", 2))
manager.new_task(("сдать дз", 2))
print(manager)


