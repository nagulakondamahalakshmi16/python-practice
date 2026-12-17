# Base Class
class Person:
    def show(self):
        print("Person")


# First Parent
class Student(Person):
    def show(self):
        super().show()
        print("Student")


# Second Parent
class Employee(Person):
    def show(self):
        super().show()
        print("Employee")


# Child Class
class Assistant(Student, Employee):
    def show(self):
        super().show()
        print("Assistant")


# Create Object
a = Assistant()

# Method Calling
a.show()

# Display MRO
print("MRO:")
print([c.__name__ for c in Assistant.__mro__])
