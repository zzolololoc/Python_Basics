# TODO здесь писать код
import os


class WorkingFiles:

    def __init__(self):
        self.current_dir = os.getcwd()
        self.py_files = []
        self.count_lines = 0


    def search_py_files(self):
        for dirpath, dirnames, filenames in os.walk(os.path.join(self.current_dir)):
            for filename in filenames:
                if filename.endswith('.py'):
                    full_path = os.path.join(dirpath, filename)
                    self.py_files.append(full_path)


    def count_py_files(self):
        for py_file in self.py_files:
            try:
                with open(py_file, "r", encoding="utf-8") as file:
                    for line in file:
                        stripped_line = line.strip()
                        if stripped_line and not stripped_line.startswith('#'):
                            self.count_lines += 1
            except Exception:
                print(f'Не удалось открыть файл {py_file}!')


def main():
    work_files = WorkingFiles()
    work_files.search_py_files()
    work_files.count_py_files()
    print(work_files.count_lines)


if __name__ == '__main__':
    main()

