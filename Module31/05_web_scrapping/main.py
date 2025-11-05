import json

import requests
import re
# TODO здесь писать код
# В данном случае запрос request.get заменен на загрзку сайта из файла html
def search(header="h3", site=False, file=False):
    """
    Функциия для поиска по URl и/или в Репозитории
    :param header: заголовок (то что будем искать)
    :param site: URL сайта к которому делаем запрос
    :param file: JSON файл
    :return: total_headers
    """
    total_headers = {}
    if file:
        find_headers = []
        with open('examples.html', 'r') as f:
            text = f.read()
            for line in text.splitlines():
                search = re.findall(f"(<{header}>(.*?)</{header}>)", line)
                if len(search) != 0:
                    search_group = search[0][1]
                    find_headers.append(search_group)
        total_headers["file"] = find_headers
    if site:
        find_headers = []
        site = requests.get(site)
        if site.status_code != 200:
            total_headers["site"] = "К сожалению не удалось получить доступ к сайту..."
        else:
            text = site.text
            for line in text.splitlines():
                search = re.findall(f"(<{header}.*?>(.*?)</{header}>)", line)
                if len(search) != 0:
                    search_group = search[0][1]
                    find_headers.append(search_group)
            total_headers["site"] = find_headers
    return total_headers


def main():
    print("Приветствую тебя,Маленький хакер..."
          "\nЗдесь ты можешь сделать запрос на сайт или на файл..."
          "выбирай!"
          "\n1 - Найти по URL ссылке"
          "\n2 - Найти файл из репозитория"
          "\n3 - Найти и то и  другое!"
          "\n0 - Выход")
    answer = input("Введите ответ: ")
    if answer == "1":
        url = input("Введите URL: ")
        headers = input("Что ищем: ")
        result = search(header=headers, site=url)
        print(result)
    elif answer == "2":
        result = search(file=True)
        print(result)
    elif answer == "3":
        url = input("Введите URL: ")
        headers = input("Что ищем: ")
        result = search(header=headers, site=url, file=True)
        print(result)
    elif answer == "0":
        return

if __name__ == "__main__":
    main()
