import random

class Warrior:


    def __init__(self, name, damage, hp=100):
        self.name = name
        self.damage = damage
        self.hp = hp

    def get_hp(self):
        return self.hp

    def get_damage(self):
        return self.damage

    def get_name(self):
        return self.name

    @staticmethod
    def war(_which_will_hit):
        if _which_will_hit == warrior_1:
            warrior_2.hp -= warrior_1.damage
        elif _which_will_hit == warrior_2:
            warrior_1.hp -= warrior_2.damage
        if warrior_1.hp <= 0:
            warrior_1.hp = 0
        elif warrior_2.hp <= 0:
            warrior_2.hp = 0

    @staticmethod
    def info(_which_will_hit):
        print(f"Сейчас атакует {which_will_hit.name} с уроном {which_will_hit.damage}"
              f"\nТекущее ХП войнов: \n{warrior_1.name} = {warrior_1.hp} ХП"
              f"\n{warrior_2.name} = {warrior_2.hp} ХП")
        if warrior_1.hp <= 0:
            print(warrior_1.get_name(), "Храбро погиб!")
        elif warrior_2.hp <= 0:
            print(warrior_2.get_name(), "Храбро погиб!!")

while True:
    try:
        warrior_1 = Warrior(input("Введите имя Воина: "), int(input("Введите урон воина: ")))

        warrior_2 = Warrior(input("Введите имя Воина: "), int(input("Введите урон воина: ")))
        break
    except ValueError:
        print("Введен неправильный дамаг!")

while warrior_1.get_hp() > 0 and warrior_2.get_hp() > 0:
    which_will_hit = random.choice((warrior_1, warrior_2))
    warrior_1.war(which_will_hit)
    warrior_1.info(which_will_hit)


if warrior_1.get_hp() <= 0:
    print(f"Победил {warrior_2.get_name()}")
elif warrior_2.get_hp() <= 0:
    print(f"Победил {warrior_1.get_name()}")
