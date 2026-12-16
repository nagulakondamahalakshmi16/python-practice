# 1. Built-in Functions
marks = [85, 90, 75, 95, 80]

print("Total:", sum(marks))
print("Maximum:", max(marks))
print("Minimum:", min(marks))
print("Length:", len(marks))

# 2. User-defined Function
def welcome():
    print("Welcome to Student Management")

welcome()

# 3. Parameters and Arguments
def student(name, age):
    print("Name:", name)
    print("Age:", age)

student("Ravi", 20)

# 4. Positional and Keyword Arguments
def details(name, branch):
    print(name, branch)

details("Priya", "CSE")
details(branch="CSE", name="Ravi")

# 5. Default Argument
def college(name="ANITS"):
    print("College:", name)

college()
college("ABC College")

# 6. Return Statement
def calculate(a, b):
    return a + b

print("Addition:", calculate(10, 20))

# 7. *args
def total_marks(*args):
    print("Total Marks:", sum(args))

total_marks(80, 90, 85, 95)

# 8. **kwargs
def student_info(**kwargs):
    for key, value in kwargs.items():
        print(key, ":", value)

student_info(name="Ravi", branch="CSE", age=20)

# 9. Global and Local Scope
x = 100

def scope():
    y = 50
    print("Global:", x)
    print("Local:", y)

scope()

# 10. Recursion
def factorial(n):
    if n == 1:
        return 1
    return n * factorial(n - 1)

print("Factorial:", factorial(5))

# 11. Lambda Function
square = lambda x: x * x

print("Square:", square(5))

# 12. map()
numbers = [1, 2, 3, 4]

result = list(map(lambda x: x * 2, numbers))
print("Map:", result)

# 13. filter()
result = list(filter(lambda x: x % 2 == 0, numbers))
print("Filter:", result)

# 14. reduce()
from functools import reduce

result = reduce(lambda a, b: a + b, numbers)
print("Reduce:", result)

# 15. Closure
def outer():
    message = "Hello"

    def inner():
        print(message)

    return inner

greet = outer()
greet()

# 16. Decorator
def decorate(func):
    def wrapper():
        print("Before Function")
        func()
        print("After Function")
    return wrapper

@decorate
def display():
    print("Student Details")

display()
