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
        if self.satiety >= 10:
            self.satiety -= 10
            self.home.money += 5000
            print(f"{self.name} работал. Денег в доме: {self.home.money}, сытость: {self.satiety}")
        else:
            print(f"{self.name} слишком голоден(а), чтобы работать.")

    def eat(self):
        if not self.live:
            print(f"{self.name} уже не жив.")
            return
        if self.home.food >= 10:
            self.satiety += 15
            self.home.food -= 10
            print(f"{self.name} поел(а). Сытость: {self.satiety}")
        else:
            print(f"{self.name} не может поесть, еды нет.")


    def game(self):
        if not self.live:
            print(f"{self.name} уже не жив.")
            return
        print(f"{self.name} поиграл(а), -10 сытости")
        self.satiety -= 5


    def shop(self):
        if not self.live:
            print(f"{self.name} уже не жив.")
            return
        if self.home.money >= 5000:
            self.home.money -= 5000
            self.home.food += 50
            print(f"{self.name} купил(а) еды. Еды в доме: {self.home.food}")
        else:

            print(f"{self.name} не может купить еду, мало денег.")


    def check_live(self):
        if self.satiety <= 0:
            self.live = False
            print(f"{self.name} умер от голода!")


    def act(self):
        randon_cube = random.randint(1, 6)
        if self.satiety < 20:
            self.eat()
        if self.home.food < 10:
            self.shop()
        if self.home.money < 50:
            self.work()
        if randon_cube == 1:
            self.work()
        elif randon_cube == 2:
            self.eat()
        else:
            self.game()
        self.check_live()

class Home:
    def __init__(self):
        self.food = 50
        self.money = 0
        if self.money < 0:
            raise ValueError("Денег не может быть меньше нуля,в долг никто не даст!")
        if self.food < 0:
            raise ValueError("Еды не может быть меньше чем ничего!")


def main():
    _house = Home()
    person1 = People("Артём", _house)
    person2 = People("Ирина", _house)

    for day in range(1, 365 + 1):
        print(f"\nДень {day}")
        for person in [person1, person2]:
            person.act()
        print(f"В доме еды: {_house.food}, денег: {_house.money}")
        for person in [person1, person2]:
            status = "жив" if person.live else "мертв"
            print(f"{person.name} — сытость: {person.satiety}, статус: {status}")
            if status == "мертв":
                print(f"{person.name} - умер, ИГРА ОКОНЧЕНА!")
                return


main()


