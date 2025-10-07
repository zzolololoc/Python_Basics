class Stack:
    def __init__(self):
        self._items = []

    def add_item(self, item):
        key, values = list(item.items())[0]
        for d in self._items:
            d_key, d_values = list(d.items())[0]
            if d_key == key:
                d_values.extend(values)
                return
        else:
            self._items.append(item)

    def delete_item(self):
        self._items.pop(0)


class TaskManager:
    def __init__(self):
        self.stack = Stack()

    def new_task(self, name_tax, priority):
        self.stack.add_item({priority: [name_tax]})

    def delete_task(self):
        self.stack.delete_item()

    def __str__(self):
        return "\n".join([f"{list(d.keys())[0]}: {list(d.values())[0]}" for d in sorted(self.stack._items, key=lambda d: list(d.keys())[0])])


manager = TaskManager()
manager.new_task("сделать уборку", 4)
manager.new_task("помыть посуду", 4)
manager.new_task("отдохнуть", 1)
manager.new_task("поесть", 2)
manager.new_task("сдать дз", 2)

print(manager)


