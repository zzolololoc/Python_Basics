# TODO здесь писать код

site = {
	'html': {
		'head': {
			'title': 'Мой сайт'
		},
		'body': {
			'h2': 'Здесь будет мой заголовок',
			'div': 'Тут, наверное, какой-то блок',
			'p': 'А вот здесь новый абзац'
		}
	}
}


def search(data, key, _maximum_depth=0, answer_depth=False):
    if answer_depth:
        if _maximum_depth <= 0:
            print("Кол-во попыток вышло... :(")
            # print("Ретёрн из за кол-во попыток: ")
            # это я логировал если что (далее тоже)
            return None
        if key in data:
            # print("Ретёрн из дата кей 1")
            return data[key]
        elif key not in data:
            for sub_data in data.values():
                if isinstance(sub_data, dict):
                    result = search(sub_data, key, _maximum_depth - 1, True)
                    if result:
                        # print("Ретёрн из первого резальта")
                        return result
    elif not answer_depth:
        if key in data:
            # print("Ретёрн из дата кей 2")
            return data[key]
        elif key not in data:
            for sub_data in data.values():
                if isinstance(sub_data, dict):
                    result = search(sub_data, key)
                    if result:
                        # print("Ретёрн из второго резальта")
                        return result
    else:
        # print("Ретёрн из else: ")
        return None




search_key = input("Введите искомый ключ: ")
maximum_depth = input("Хотите ввести максимальную глубину? Y/N: ").upper()
if maximum_depth == "Y":
    maximum_depth = int(input("Введите максимальную глубину вложенности: "))
    print(search(site, search_key, _maximum_depth=maximum_depth, answer_depth=True))
elif maximum_depth == "N":
    print(search(site, search_key))

