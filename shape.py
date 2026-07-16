# pylint: disable=too-few-public-methods missing-module-docstring
pass
import math

# 1. ADIM: Shape sınıfını oluşturuyoruz
class Shape:
    def __init__(self, name, color):
        self.name = name
        self.color = color

    def say_name(self):
        return f"My name is {self.name}"


# 2. ADIM: Rectangle sınıfını Shape'ten inherit ederek oluşturuyoruz
class Rectangle(Shape):
    def __init__(self, name, color, width, height):
        # Üst sınıfın (Shape) init metodunu çağırıp ortak özellikleri aktarıyoruz
        super().__init__(name, color)
        self.width = width
        self.height = height

    # say_name metodunu override (yeniden yazma) ediyoruz
    def say_name(self):
        return f"My name is {self.name} and I am a Rectangle"

    # Alan hesabı: genişlik * yükseklik
    def area(self):
        return self.width * self.height

    # Çevre hesabı: 2 * (genişlik + yükseklik)
    def perimeter(self):
        return 2 * (self.width + self.height)


# 3. ADIM: Circle sınıfını Shape'ten inherit ederek oluşturuyoruz
class Circle(Shape):
    def __init__(self, name, color, radius):
        # Ortak özellikleri üst sınıfa paslıyoruz
        super().__init__(name, color)
        self.radius = radius

    # say_name metodunu override ediyoruz
    def say_name(self):
        return f"My name is {self.name} and I am a Circle"

    # Alan hesabı: pi * r^2
    def area(self):
        return math.pi * (self.radius ** 2)

    # Çevre hesabı: 2 * pi * r
    def perimeter(self):
        return 2 * math.pi * self.radius
