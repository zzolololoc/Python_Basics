# TODO здесь писать код
import os
import pathlib
from data.text_generator import error_generator


def error_log_generator(file_path: str) -> str:
    """Функция для записи ошибок в отдельный txt файл"""
    with open(file_path, 'r') as path:
        for line in path:
            if "ERROR" in line:
                yield line

def main():
    """Мейн который использует функцию из другого файла чтоб сгенерировать файл (если такого нет) и использует функции"""
    input_file_path = os.path.join(pathlib.Path(__file__).parent.absolute(),'data', 'work_logs.txt')
    if not os.path.exists(input_file_path):
        error_generator(input_file_path)
    output_file_path = os.path.join(pathlib.Path(__file__).parent.absolute(), 'output.txt')
    try:
        with open(output_file_path, 'w') as output:
            for error_line in error_log_generator(input_file_path):
                output.write(error_line)
        print("Файл успешно обработан.")
    except FileNotFoundError:
        error_generator(input_file_path)
        error_log_generator(output_file_path)
    except Exception:
        print("Непредвиденная ошибка")


if __name__ == '__main__':
    main()