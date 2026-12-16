student = {
    "name": "Maha",
    "age": 19,
    "branch": "CSC"
}

print("Original Dictionary:", student)

student["cgpa"] = 9.3
print("After Adding:", student)

print("Student Name:", student.get("name"))

print("Keys:", list(student.keys()))

print("Values:", list(student.values()))

print("Items:", list(student.items()))

print("Student Details:")
for key, value in student.items():
    print(key, ":", value)

student.update({"age": 21, "city": "Hyderabad"})
print("After Update:", student)

student.pop("city")
print("After Pop:", student)

removed = student.popitem()
print("Removed Item:", removed)

student.setdefault("college", "ANITS")
student.setdefault("name", "Priya")
print("After Setdefault:", student)
keys = ["Python", "Java", "C"]
new_dict = dict.fromkeys(keys, 0)
print("New Dictionary:", new_dict)

copy_dict = student.copy()
copy_dict["grade"] = "A"

print("Original:", student)
print("Copied:", copy_dict)

del student["age"]
print("After Delete:", student)

squares = {x: x*x for x in range(1, 5)}
print("Squares Dictionary:", squares)

student.clear()
print("After Clear:", student)
