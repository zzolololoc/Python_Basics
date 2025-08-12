violator_songs = [
    ['World in My Eyes', 4.86],
    ['Sweetest Perfection', 4.43],
    ['Personal Jesus', 4.56],
    ['Halo', 4.9],
    ['Waiting for the Night', 6.07],
    ['Enjoy the Silence', 4.20],
    ['Policy of Truth', 4.76],
    ['Blue Dress', 4.29],
    ['Clean', 5.83]
]


# TODO здесь писать код


def search_music():
    lover_music = []
    quantity = int(input("Введите кол-во песен: "))
    for num_1 in range(quantity):
        music_input = input("Введите название песни: ")
        for name, duration in violator_songs:
            if name == music_input:
                lover_music.append([name, duration])
                break
        else:
            print("Такой песни нет!")

    return lover_music


def calculate_duration(lover_music):
    duration = 0
    for name, _duration in lover_music:
        duration += _duration

    return duration


lover_music = search_music()
print(calculate_duration(lover_music))
