# TODO здесь писать код

class Parents:
    def __init__(self, name, age, child_characters):
        self.name = name
        self.age = age
        self.list_children = []
        for child in child_characters:
            name_ch, age_ch, calmness_ch, hunger_ch = child
            if abs(self.age - age_ch) < 16:
                print("Ошибка,Разница в возрасте должна быть не меньше 16 лет!")
            else:
                self.list_children.append(Children(name_ch, age_ch, calmness_ch, hunger_ch))


    def info(self):
        print(f"имя: {self.name}"
              f"\nВозраст {self.age}"
              f"\nДети: ")
        for i in self.list_children:
            i.info()


    def child_down(self, child):
        child.calmness = True


    def feed_child(self, child):
        child.hunger = True


class Children:
    def __init__(self, name, age, calmness, hunger):
        self.name = name
        self.age = age
        self.calmness = calmness
        self.hunger = hunger


    def info(self):
        print(f"Имя: {self.name}"
              f"\nВозраст {self.age}"
              f"\nСостояние спокойствия: {self.calmness}"
              f"\nСостояние голода: {self.hunger}")


def main():
    children_list = [
        ["Никита", 4, True, False],
        ["Яна", 5, False, True],
        ["Ебучий Кирилл", 12, False, False]
    ]
    mother = Parents("Ольга", 34, children_list)
    while True:
        print("вы можете: "
              "\n1.Сообщить информацию о себе."
              "\n2.Успокоить детей."
              "\n3.Покормить детей."
              "\n0.Выход")
        answer = int(input("Выберите действие: "))
        if answer == 1:
            mother.info()
        elif answer == 2:
            for kid in mother.list_children:
                if not kid.calmness:
                    mother.child_down(kid)
                    print(f"{kid.name}, теперь спокоен")
        elif answer == 3:
            for kid in mother.list_children:
                if not kid.hunger:
                    mother.feed_child(kid)
                    print(f"{kid.name}, теперь сыт")
        elif answer == 0:
            break

main()