# TODO здесь писать код
class Matrix:
    def __init__(self, rows, cols):
        self.rows = rows
        self.cols = cols

        self.data = [[0 for _ in range(cols)] for _ in range(rows)]

    def __str__(self):
        return '\n'.join('\t'.join(str(cell) for cell in row) for row in self.data)

    def add(self, other):
        if self.rows != other.rows or self.cols != other.cols:
            raise ValueError("Матрицы должны иметь одинаковые размеры для сложения")

        result = Matrix(self.rows, self.cols)
        for i in range(self.rows):
            for j in range(self.cols):
                result.data[i][j] = self.data[i][j] + other.data[i][j]
        return result

    def subtract(self, other):
        if self.rows != other.rows or self.cols != other.cols:
            raise ValueError("Матрицы должны иметь одинаковые размеры для вычитания")

        result = Matrix(self.rows, self.cols)
        for i in range(self.rows):
            for j in range(self.cols):
                result.data[i][j] = self.data[i][j] - other.data[i][j]
        return result

    def multiply(self, other):
        if self.cols != other.rows:
            raise ValueError("Число столбцов первой матрицы должно совпадать с числом строк второй для умножения")

        result = Matrix(self.rows, other.cols)
        for i in range(self.rows):
            for j in range(other.cols):
                sum_value = 0
                for k in range(self.cols):
                    sum_value += self.data[i][k] * other.data[k][j]
                result.data[i][j] = sum_value
        return result

    def transpose(self):
        result = Matrix(self.cols, self.rows)
        for i in range(self.rows):
            for j in range(self.cols):
                result.data[j][i] = self.data[i][j]
        return result


# Пример использования
if __name__ == "__main__":
    m1 = Matrix(2, 3)
    m1.data = [[1, 2, 3], [4, 5, 6]]

    m2 = Matrix(2, 3)
    m2.data = [[7, 8, 9], [10, 11, 12]]

    m3 = Matrix(3, 2)
    m3.data = [[1, 2], [3, 4], [5, 6]]

    print("Матрица 1:")
    print(m1)
    print("\nМатрица 2:")
    print(m2)
    print("\nСложение матриц:")
    print(m1.add(m2))
    print("\nВычитание матриц:")
    print(m1.subtract(m2))
    print("\nУмножение матриц:")
    print(m1.multiply(m3))
    print("\nТранспонирование матрицы 1:")
    print(m1.transpose())