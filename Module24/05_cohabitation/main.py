# TODO здесь писать код
import random

class People:

    def __init__(self, name, house):
        self.name = name
        self.satiety = 50
        self.home = house
        self.live = True


    def work(self):
        if not self.live:
            print(f"{self.name} уже не жив.")
            return
        if self.satiety >= 15:
            self.satiety -= 15
            self.home.money += 1500
            print(f"{self.name} работал. Денег в доме: {self.home.money}, сытость: {self.satiety}")
        else:
            print(f"{self.name} слишком голоден, чтобы работать.")

    def eat(self):
        if not self.live:
            print(f"{self.name} уже не жив.")
            return
        if self.home.food < 20:
            self.satiety += 10
            self.home.food -= 10
            print(f"{self.name} поел. Сытость: {self.satiety}")
        else:
            print(f"{self.name} не может поесть, еды нет.")


    def game(self):
        if not self.live:
            print(f"{self.name} уже не жив.")
            return
        self.satiety -= 10


    def shop(self):
        if not self.live:
            print(f"{self.name} уже не жив.")
            return
        if self.home.money >= 1000:
            self.home.money -= 1000
            self.home.food += 25
            print(f"{self.name} купил еды. Еды в доме: {self.home.food}")
        else:
            print(f"{self.name} не может купить еду, мало денег.")


    def check_live(self):
        if self.satiety <= 0:
            self.live = False
            print(f"{self.name} умер от голода!")


    def act(self):
        if self.satiety < 20:
            self.eat()
        elif self.home.food < 20:
            self.shop()
        elif self.home.money < 500:
            self.work()
        else:
            if random.choice([True, False]):
                self.work()
            else:
                self.game()
        self.check_live()

class Home:
    def __init__(self):
        self.food = 50
        self.money = 0




_house = Home()
person1 = People("Артём", _house)
person2 = People("Ирина", _house)
person3 = People("Саша", _house)
person4 = People("Ольга", _house)

for day in range(1, 365):
    print(f"\nДень {day}")
    for person in [person1, person2, person3, person4]:
        person.act()
    print(f"В доме еды: {_house.food}, денег: {_house.money}")
    for person in [person1, person2, person3, person4]:
        status = "жив" if person.live else "мертв"
        print(f"{person.name} — сытость: {person.satiety}, статус: {status}")


