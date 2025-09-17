# TODO здесь писать код
import os


def info_directory(_path_directory):
    if os.path.exists(_path_directory):
        _mb_total = 0
        _total_catalog = 0
        _total_files = 0
        for dirpath, dirnames, filenames in os.walk(_path_directory):
            for _file in filenames:
                file_path = os.path.join(dirpath, _file)
                # print(f"dirpath = {dirpath}, \nfile = {_file}\nfile_pass = {file_path}")
                _mb_total += os.path.getsize(file_path)
            _total_catalog += len(dirnames)
            _total_files += len(filenames)

        return _mb_total, _total_catalog, _total_files
        #     print(dirpath)
        #     print(f"Количество подкаталогов: {len(dirnames)}")
        #     print(f"Количество файлов: {len(filenames)}")
        #     print(f"Общий вес файлов в кб: {round((_mb_total / 1024), 2)}")
    else:
        print("нет такого пути!")
        return None, None, None


def main():
    path_directory = os.path.join(input("Введите путь к директории: "))
    mb_total, total_catalog, total_files = info_directory(path_directory)
    print(f"общее Количество подкаталогов: {total_catalog}")
    print(f"общее Количество файлов: {total_files}")
    print(f"Общий вес файлов в кб: {round((mb_total / 1024), 2)}")


main()