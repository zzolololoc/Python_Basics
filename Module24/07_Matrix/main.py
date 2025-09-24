import numpy as np

class Matrix:
    def __init__(self, _height, _width):
        self.height = _height
        self.width = _width

        self.data = [[0 for _ in range(_height)] for _ in range(_width)]

    def __str__(self):
        return '\n'.join('\t'.join(str(cell) for cell in row) for row in self.data)


    def __add__(self, other):
        try:
            result = Matrix(self.height, self.width)
            result.data = self.data + other.data
            return result
        except IndexError:
            return "Матрица должна быть одинакова"


    def __sub__(self, other):
        try:
            result = Matrix(self.height, self.width)
            result.data = self.data - other.data
            return result
        except:
            raise IndexError("Матрица должна быть одинакова")


    def __mul__(self, other):
        result = Matrix(self.height, self.width)
        result.data = np.dot(np.array(self.data), other.data)
        return result

    def transpose(self):
        result = Matrix(self.height, self.width)
        result.data = np.transpose(np.array(self.data))
        return result

# Создание экземпляров класса Matrix
m1 = Matrix(2, 3)
m1.data = np.array([[1, 2, 3], [4, 5, 6]])

m2 = Matrix(2, 3)
m2.data = np.array([[7, 8, 9], [10, 11, 12]])


# Тестирование операций
print("Матрица 1:")
print(m1)

print("Матрица 2:")
print(m2)

print("Сложение матриц:")
print(m1 + m2)

print("Вычитание матриц:")
print(m1 - m2)

m3 = Matrix(3, 2)
m3.data = [[1, 2], [3, 4], [5, 6]]

print("Умножение матриц:")
print(m1 * m3)

print("Транспонирование матрицы 1:")
print(m1.transpose())

