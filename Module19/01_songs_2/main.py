from unicodedata import digit

violator_songs = {
    'World in My Eyes': 4.86,
    'Sweetest Perfection': 4.43,
    'Personal Jesus': 4.56,
    'Halo': 4.9,
    'Waiting for the Night': 6.07,
    'Enjoy the Silence': 4.20,
    'Policy of Truth': 4.76,
    'Blue Dress': 4.29,
    'Clean': 5.83
}

# TODO здесь писать код


def counting_minutes(songs_dict):
    # отвечает за общий подсчёт минут всех песен которые выбрал пользователь и возвращает результат подсчёта
    number_minutes = 0.0
    for songs in range(1, songs_dict + 1):
        while True:
            songs_name = input(f"Название {songs} песни: ")
            result = violator_songs.get(songs_name)
            if result:
                number_minutes += result
                break
            else:
                print("Такой песни нет")
    return number_minutes

def main():
    # отвечает запрос и контроль ввода пользователя по кол-ву песен,а так же завершению программы
    while True:
        numbers_songs = input("Сколько песен выбрать?: ")
        if numbers_songs.isdigit():
            if numbers_songs == "0":
                print("Завершение программы...")
                return
            result = counting_minutes(int(numbers_songs))
            print(f"Общее время звучания песен: {round(result, 2)} минуты")
        else:
            print("Ошибка: введите целое число! ")

main()



