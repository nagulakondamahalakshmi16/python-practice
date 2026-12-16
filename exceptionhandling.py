import logging

# 1. Logging Configuration
logging.basicConfig(
    filename="student.log",
    level=logging.ERROR
)

# 2. Custom Exception
class InvalidAgeError(Exception):
    pass

# 3. Function with Exception
def register(age):

    # 4. Raise
    if age < 18:
        raise InvalidAgeError("Age must be 18 or above")

    return "Registration Successful"


# 5. Try and Except
try:
    age = int(input("Enter Age: "))

    result = register(age)

# 6. Multiple Except
except ValueError:
    print("Enter a valid number")

except InvalidAgeError as e:
    print("Custom Error:", e)
    logging.error(e)

# 7. Else
else:
    print(result)

# 8. Finally
finally:
    print("Registration Process Completed")


# 9. Exception Propagation
def first():
    second()

def second():
    raise ValueError("Error from second function")

try:
    first()
except ValueError as e:
    print("Propagated Error:", e)


# 10. Exception Hierarchy
try:
    numbers = [10, 20]
    print(numbers[5])
except IndexError:
    print("Index Error")
except Exception:
    print("General Exception")


# 11. Context Manager
with open("sample.txt", "w") as f:
    f.write("Python Exception Handling")

print("File handled successfully")
