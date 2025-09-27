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


#####################
from typing import List, Union, overload
import numbers

class Matrix:
    """Класс матрицы на чистом Python"""
    
    def __init__(self, rows: int, cols: int, data: List[List[float]] = None):
        if rows <= 0 or cols <= 0:
            raise ValueError("Размеры матрицы должны быть положительными")
        
        self.rows = rows
        self.cols = cols
        
        if data is not None:
            self._validate_data(data)
            self._data = data
        else:
            self._data = [[0.0] * cols for _ in range(rows)]
    
    def _validate_data(self, data: List[List[float]]):
        """Проверка корректности данных"""
        if len(data) != self.rows:
            raise ValueError(f"Ожидается {self.rows} строк, получено {len(data)}")
        
        for i, row in enumerate(data):
            if len(row) != self.cols:
                raise ValueError(f"Строка {i}: ожидается {self.cols} столбцов, получено {len(row)}")
            
            for j, value in enumerate(row):
                if not isinstance(value, numbers.Number):
                    raise ValueError(f"Элемент [{i}][{j}] должен быть числом")
    
    @property
    def data(self) -> List[List[float]]:
        """Возвращает копию данных"""
        return [row.copy() for row in self._data]
    
    def __str__(self) -> str:
        return '\n'.join('\t'.join(f"{cell:.2f}" for cell in row) for row in self._data)
    
    def __add__(self, other: 'Matrix') -> 'Matrix':
        """Сложение матриц"""
        if self.rows != other.rows or self.cols != other.cols:
            raise ValueError("Матрицы должны быть одинакового размера для сложения")
        
        result = Matrix(self.rows, self.cols)
        for i in range(self.rows):
            for j in range(self.cols):
                result._data[i][j] = self._data[i][j] + other._data[i][j]
        return result
    
    def __sub__(self, other: 'Matrix') -> 'Matrix':
        """Вычитание матриц"""
        if self.rows != other.rows or self.cols != other.cols:
            raise ValueError("Матрицы должны быть одинакового размера для вычитания")
        
        result = Matrix(self.rows, self.cols)
        for i in range(self.rows):
            for j in range(self.cols):
                result._data[i][j] = self._data[i][j] - other._data[i][j]
        return result
    
    def __mul__(self, other: Union['Matrix', numbers.Number]) -> 'Matrix':
        """Умножение матрицы на матрицу или число"""
        if isinstance(other, numbers.Number):
            # Умножение на скаляр
            result = Matrix(self.rows, self.cols)
            for i in range(self.rows):
                for j in range(self.cols):
                    result._data[i][j] = self._data[i][j] * other
            return result
        
        elif isinstance(other, Matrix):
            # Умножение матриц
            if self.cols != other.rows:
                raise ValueError(
                    f"Количество столбцов первой матрицы ({self.cols}) "
                    f"должно равняться количеству строк второй ({other.rows})"
                )
            
            result = Matrix(self.rows, other.cols)
            for i in range(self.rows):
                for j in range(other.cols):
                    sum_val = 0.0
                    for k in range(self.cols):
                        sum_val += self._data[i][k] * other._data[k][j]
                    result._data[i][j] = sum_val
            return result
        
        else:
            raise TypeError("Можно умножать только на число или матрицу")
    
    def transpose(self) -> 'Matrix':
        """Транспонирование матрицы"""
        result = Matrix(self.cols, self.rows)
        for i in range(self.rows):
            for j in range(self.cols):
                result._data[j][i] = self._data[i][j]
        return result
    
    def __eq__(self, other: 'Matrix') -> bool:
        """Проверка равенства матриц"""
        if not isinstance(other, Matrix):
            return False
        if self.rows != other.rows or self.cols != other.cols:
            return False
        return self._data == other._data

# Пример использования
if __name__ == "__main__":
    # Создание матриц
    m1 = Matrix(2, 3)
    m1._data = [[1, 2, 3], [4, 5, 6]]  # Для демонстрации
    
    m2 = Matrix(2, 3)
    m2._data = [[7, 8, 9], [10, 11, 12]]
    
    print("Матрица 1:")
    print(m1)
    print("\nМатрица 2:")
    print(m2)
    
    print("\nСложение:")
    print(m1 + m2)
    
    print("\nУмножение на скаляр:")
    print(m1 * 2)
