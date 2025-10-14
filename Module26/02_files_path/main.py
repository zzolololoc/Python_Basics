# TODO здесь писать код
import platform
import os


def gen_files_path(path=None) -> list:
    """
    функция которая использует os.walk и проходится по директории указанной пользователем
    библиотеки из версии Python 3.13
    :param path: путь,который передает пользователь.
    :return: list, состоящий из текущего каталог и путям к файлам.
    """
    data = []
    if path is None:
        if platform.system() == 'Windows':
            path = 'C:\\'
        else:
            path = "/"

    for dirpath, dirnames, filenames in os.walk(os.path.join(path)):
        data.append(dirpath)
        # print(f'Текущий каталог: {dirpath}')
        # print('-' * 20)
        for filename in filenames:
            file_path = os.path.join(dirpath, filename)
            data.append(file_path)
        #     print(f'путь к файлу: {file_path}')
        # print('-' * 20)
    return data


def write_file(gen_files) -> None:
    """
    фунция для записи в файл все пути файлов.
    :param gen_files:
    :return: None
    """
    with open("data.txt", "w", encoding="utf-8") as file_data:
        file_data.write("\n".join(gen_files))

def main() -> None:
    """
    Запрашивает у пользователя путь к файлу.
    Проверяет сразу существует ли такой путь.
    Если существует вызывает функицю Gen_files_path.
    в остальных случаях принтует что указан неверный путь.
    так же ловит ошибки через except.
    :return: None
    """
    try:
        answer = input("Хотите ли вводить путь? \n1 - Да \n2 - Нет \n0 - Выход\nОтвет: ")
        if answer == '1':
            user_path = input("Введите путь к папке,пример(C:\\Program Files): ")
            if os.path.exists(user_path):
                gen_files = gen_files_path(user_path)
                for file in gen_files:
                    print(file)
                write_file(gen_files)
            else:
                print("Такого пути нет!")
        elif answer == '2':
            gen_files = gen_files_path()
            write_file(gen_files)
    except FileNotFoundError:
        print("Указан неверный путь")
    except Exception:
        print("Непредвиденная ошибка")


if __name__ == '__main__':
    main()

