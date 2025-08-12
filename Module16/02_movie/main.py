films = ['Крепкий орешек', 'Назад в будущее', 'Таксист',
         'Леон', 'Богемская рапсодия', 'Город грехов',
         'Мементо', 'Отступники', 'Деревня']

# TODO здесь писать код

favorites_films = []

quanitity_films = int(input("Сколько фильмов хотите добавить: "))

for _ in range(quanitity_films):
    input_name_films = input("Введите название фильма: ")
    if input_name_films in films:
        print(f"Фильм {input_name_films} добавлен в избранное!")
        favorites_films.append(input_name_films)
    else:
        print(f"Ошибка: фильма {input_name_films} у нас нет :(")

print("Ваш список любимых фильмов:", end=" ")
for film in favorites_films:
    print(film, end=", ")