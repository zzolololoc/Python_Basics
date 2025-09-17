# TODO здесь писать код
import os


def first_tour_input_info():
    create_file = open("first_tour.txt", "w+")
    k_balls = input("Введите кол-во баллов для прохождения во второй тур: ")
    create_file.write(k_balls + "\n")
    participants_count = int(input("Введите кол-во участников: "))
    for i in range(participants_count):
        participants_input = input("Введите фамилию имя и кол-во баллов участника через ПРОБЕЛ: ")
        create_file.write(participants_input + "\n")
    create_file.close()


def sorted_second_tour():
    first_tour = open("first_tour.txt", "r")
    data = first_tour.read().split("\n")
    first_tour.close()
    k_balls = data.pop(0)
    data.pop(len(data) - 1)
    # print(k_balls)
    # print(data)
    qualified = []
    second_tour = open("second_tour.txt", "w")
    for idx, person in enumerate(data, start=1):
        # print(idx)
        # print(person)
        family, name, points = person.split()
        if int(points) >= int(k_balls):
            info = f"{idx}) {name[0].upper()}. {family} {points}\n"
            qualified.append(info)
    second_tour.seek(0)
    second_tour.write(str(len(qualified)) + "\n")
    for line in qualified:
        second_tour.write(line)



first_tour_input_info()
sorted_second_tour()
