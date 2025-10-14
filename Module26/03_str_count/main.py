# TODO здесь писать код
import os

#hello
class WorkingFiles:

    def __init__(self):
        self.current_dir = os.getcwd()
        self.py_files = []
        self.count_str = 0


    def search_py_files(self):
        for dirpath, dirnames, filenames in os.walk(os.path.join(self.current_dir)):
            for filename in filenames:
                if filename.endswith('.py'):
                    self.py_files.append(filename)


    def count_py_files(self):
        for py_file in self.py_files:
            try:
                with open(py_file, "r", encoding="utf-8") as file:
                    for line in file:
                        stripped_line = line.strip()
                        if stripped_line and not stripped_line.startswith('#'):
                            self.count_str += len(stripped_line)
            except Exception:
                print(f'Не удалось открыть файл {py_file}!')


def main():
    work_files = WorkingFiles()
    work_files.search_py_files()
    work_files.count_py_files()
    print(work_files.count_str)


if __name__ == '__main__':
    main()
