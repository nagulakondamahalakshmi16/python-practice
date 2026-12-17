from abc import ABC, abstractmethod

# 1. Abstraction
class Shape(ABC):

    @abstractmethod
    def area(self):
        pass


class Square(Shape):

    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side ** 2


s = Square(5)
print("Square Area:", s.area())


# 2. Operator Overloading
class Number:

    def __init__(self, value):
        self.value = value

    def __add__(self, other):
        return Number(self.value + other.value)


a = Number(10)
b = Number(20)

c = a + b
print("Addition:", c.value)


# 3. Composition (Has-a relationship)
class Engine:

    def start(self):
        print("Engine Started")


class Car:

    def __init__(self):
        self.engine = Engine()

    def drive(self):
        self.engine.start()
        print("Car is Moving")


car = Car()
car.drive()


# 4. Destructor
class Demo:

    def __del__(self):
        print("Object Destroyed")


obj = Demo()
del obj

