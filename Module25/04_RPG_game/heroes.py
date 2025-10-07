import random


class Hero:
    # Базовый класс, который не подлежит изменению
    # У каждого наследника будут атрибуты:
    # - Имя
    # - Здоровье
    # - Сила
    # - Жив ли объект
    # Каждый наследник будет уметь:
    # - Атаковать
    # - Получать урон
    # - Выбирать действие для выполнения
    # - Описывать своё состояние

    max_hp = 150
    start_power = 10


    def __init__(self, name):
        self.name = name
        self.__hp = self.max_hp
        self.__power = self.start_power
        self.__is_alive = True
        self.__class = None


    def get_class(self):
        return self.__class

    def get_hp(self):
        return self.__hp

    def get_power(self):
        return self.__power

    def set_hp(self, new_value):
        self.__hp = max(new_value, 0)


    def set_power(self, new_power):
        self.__power = new_power

    def is_alive(self):
        return self.__is_alive

    # Все наследники должны будут переопределять каждый метод базового класса (кроме геттеров/сеттеров)
    # Переопределенные методы должны вызывать методы базового класса (при помощи super).
    # Методы attack и __str__ базового класса можно не вызывать (т.к. в них нету кода).
    # Они нужны исключительно для наглядности.
    # Метод make_a_move базового класса могут вызывать только герои, не монстры.
    def attack(self, target):
        # Каждый наследник будет наносить урон согласно правилам своего класса
        raise NotImplementedError("Вы забыли переопределить метод Attack!")

    def take_damage(self, damage):
        # Каждый наследник будет получать урон согласно правилам своего класса
        # При этом у всех наследников есть общая логика, которая определяет жив ли объект.
        print("\t", self.name, "Получил удар с силой равной = ", round(damage), ". Осталось здоровья - ", round(self.get_hp()))
        # Дополнительные принты помогут вам внимательнее следить за боем и изменять стратегию, чтобы улучшить выживаемость героев
        if self.get_hp() <= 0:
            self.__is_alive = False

    def make_a_move(self, friends, enemies):
        # С каждым днём герои становятся всё сильнее.
        self.set_power(self.get_power() + 0.1)

    def __str__(self):
        # Каждый наследник должен выводить информацию о своём состоянии, чтобы вы могли отслеживать ход сражения
        raise NotImplementedError("Вы забыли переопределить метод __str__!")


class Healer(Hero):
    # Целитель:
    # Атрибуты:
    def __init__(self, name):
        super().__init__(name)
        self.__class = "Healer"
        self.shield = False
    # - магическая сила - равна значению НАЧАЛЬНОГО показателя силы умноженному на 3 (self.__power * 3)
    # Методы:

    @property
    def get_magic_power(self):
        return round(self.get_power() * 3, 2)

    def take_damage(self, damage):
        self.set_hp(self.get_hp() - (damage * 1.2))
        super().take_damage(damage)

    # - атака - может атаковать врага, но атакует только в половину силы self.__power
    # - получение урона - т.к. защита целителя слаба - он получает на 20% больше урона (1.2 * damage)
    def heal(self,target):
        healing = self.get_magic_power
        print(f"\033[32m  {self.name} отхилил(а) {target.name} на {self.get_magic_power} ХП  \033[0m")
        target.set_hp(min(target.get_hp() + self.get_magic_power, target.max_hp))

    # - исцеление - увеличивает здоровье цели на величину равную своей магической силе
    def make_a_move(self, friends, enemies):
        for friend in friends:
            if friend.get_class() == "Tank" and friend.get_hp() <= self.max_hp * 0.9:
                self.heal(friend)
                return
            elif friend.get_class() == "Attacker" and friend.get_hp() <= self.max_hp * 0.5:
                self.heal(friend)
                return
            elif friend.get_class() == "Healer" and friend.get_hp() <= self.max_hp * 0.5:
                self.heal(friend)
                return
            else:
                self.heal(random.choice(friends))


    def __str__(self):
        return (f"Целитель {self.name}"
                f"\n\tЗдоровье: {self.get_hp()}/{self.max_hp}"
                f"\n\tСила: {round(self.get_power(), 2)}"
                f"\n\tМагическая сила: {self.get_magic_power}"
                f"\n\tЖив: {self.is_alive()}")

    # - выбор действия - получает на вход всех союзников и всех врагов и на основе своей стратегии выполняет ОДНО из действий (атака,
    # исцеление) на выбранную им цель


class Tank(Hero):
    # Танк:
    # Атрибуты:
    def __init__(self, name):
        super().__init__(name)
        self.__defense = 1
        self.__class = "Tank"
        self.start_defense = 1
        self.shield = False
        self.__power = self.get_power()
    # - показатель защиты - изначально равен 1, может увеличиваться и уменьшаться
    # - поднят ли щит - танк может поднимать щит, этот атрибут должен показывать поднят ли щит в данный момент
    # Методы:

    def get_defense(self):
        return self.__defense

    def attack(self,target):
        target.set_hp(target.get_hp() - (self.get_power() // 2))
        print(f"{self.name} атакует - {target}"
              f"\n\t{target} получил Удар с силой равно  = {self.get_power()}. Осталось HP - {target.get_hp()}")
    # - атака - атакует, но т.к. доспехи очень тяжелые - наносит половину урона (self.__power)
    def take_damage(self, damage):
        self.set_hp(self.get_hp() - (damage / self.get_defense()))
        super().take_damage(damage)
    def shield_up(self):
        if not self.shield:
            self.shield = True
        self.__defense *= 2
        self.__power /= 2


    def shield_down(self):
        if self.shield:
            self.shield = False
        self.__defense = self.start_defense
        self.__power *= 2


    def make_a_move(self, friends, enemies):
        if self.get_hp() <= self.max_hp * 0.5:
            self.shield_up()
            return
        elif self.get_hp() >= self.max_hp * 0.7:
            self.shield_down()
            return
        else:
            for enemy in enemies:
                if enemy.is_alive():
                    self.attack(enemy)
                    return

    def __str__(self):
        return (f"Танк {self.name}"
                f"\n\tЗдоровье: {self.get_hp()}/{self.max_hp}"
                f"\n\tСила: {round(self.get_power(), 2)}"
                f"\n\tЗащита: {self.__defense}"
                f"\n\tЖив: {self.is_alive()}")


    # - получение урона - весь входящий урон делится на показатель защиты (damage/self.defense) и только потом отнимается от здоровья
    # - поднять щит - если щит не поднят - поднимает щит. Это увеличивает показатель брони в 2 раза, но уменьшает показатель силы в 2 раза.
    # - опустить щит - если щит поднят - опускает щит. Это уменьшает показатель брони в 2 раза, но увеличивает показатель силы в 2 раза.
    # - выбор действия - получает на вход всех союзников и всех врагов и на основе своей стратегии выполняет ОДНО из действий (атака,
    # поднять щит/опустить щит) на выбранную им цель


class Attacker(Hero):
    # Убийца:
    # Атрибуты:
    def __init__(self, name):
        super().__init__(name)
        self.power_multiply = 1
        self.__class = "Attacker"
        self.shield = False
    # - коэффициент усиления урона (входящего и исходящего)
    # Методы:
    def attack(self, target):
        target.set_hp(target.get_hp() - (self.get_power() * self.power_multiply))
        print(f"{self.name} атакует - {target}"
              f"\n\t{target} получил Удар с силой равно  = {self.get_power()}. Осталось HP - {target.get_hp()}")
        self.power_down()
    def take_damage(self, damage):
        self.set_hp(self.get_hp() - damage * (self.power_multiply / 2))
        super().take_damage(damage)

    def power_up(self):
        self.power_multiply *= 2

    def power_down(self):
        self.power_multiply /= self.power_multiply

    def make_a_move(self, friends, enemies):
        for enemy in enemies:
            if enemy.is_alive():
                if enemy.get_hp() <= 50:
                    self.attack(enemy)
                    return
                else:
                    enemy = random.choice(enemies)
                    if enemy.is_alive():
                        self.attack(enemy)
                        return

    def __str__(self):
        return (f"Убийца {self.name}"
                f"\n\tЗдоровье: {self.get_hp()}/{self.max_hp}"
                f"\n\tСила: {round(self.get_power(), 2)}"
                f"\n\t Жив: {self.is_alive()}")


    # - атака - наносит урон равный показателю силы (self.__power) умноженному на коэффициент усиления урона (self.power_multiply)
    # после нанесения урона - вызывается метод ослабления power_down.
    # - получение урона - получает урон равный входящему урона умноженному на половину коэффициента усиления урона - damage * (
    # self.power_multiply / 2)
    # - усиление (power_up) - увеличивает коэффициента усиления урона в 2 раза
    # - ослабление (power_down) - уменьшает коэффициента усиления урона в 2 раза
    # - выбор действия - получает на вход всех союзников и всех врагов и на основе своей стратегии выполняет ОДНО из действий (атака,
    # усиление, ослабление) на выбранную им цель
