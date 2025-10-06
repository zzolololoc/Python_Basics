# TODO здесь писать код
from abc import ABC, abstractmethod
import math
class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

class Circle(Shape):

    def __init__(self, radius):
        if isinstance(radius, int):
            self.radius = radius
        else:
            raise TypeError('radius must be a number')
    def area(self):
        square = math.pi * self.radius ** 2
        return square

class Rectangle(Shape):
    def __init__(self, width, height):
        if isinstance(width, int) and isinstance(height, int):
            self.width = width
            self.height = height
        else:
            raise TypeError('width and height must be integers')

    def area(self):
        square = self.width * self.height
        return square

class Triangle(Shape):
    def __init__(self, width, height):
        if isinstance(width, int) and isinstance(height, int):
            self.width = width
            self.height = height
        else:
            raise TypeError('width and height must be integers')

    def area(self):
        square = (self.width * self.height) // 2
        return square


# Примеры работы с классом:
# Создание экземпляров классов
circle = Circle(5)
rectangle = Rectangle(4, 6)
triangle = Triangle(3, 8)

# Вычисление площади фигур
circle_area = circle.area()
rectangle_area = rectangle.area()
triangle_area = triangle.area()

# Вывод результатов
print("Площадь круга:", circle_area)
print("Площадь прямоугольника:", rectangle_area)
print("Площадь треугольника:", triangle_area)
