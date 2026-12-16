import os
import csv
import json

# 1. Create Directory
os.makedirs("student_data", exist_ok=True)

# 2. File Path
file_path = "student_data/student.txt"

# 3. Write Mode
with open(file_path, "w") as f:
    f.write("Ravi\n")
    f.write("CSE\n")
    f.writelines(["Python\n", "Java\n"])

# 4. Read Mode
with open(file_path, "r") as f:
    print("Read:", f.read())

# 5. readline()
with open(file_path, "r") as f:
    print("First Line:", f.readline())

# 6. readlines()
with open(file_path, "r") as f:
    print("All Lines:", f.readlines())

# 7. Append Mode
with open(file_path, "a") as f:
    f.write("Cyber Security\n")

# 8. r+ Mode
with open(file_path, "r+") as f:
    print("Before:", f.readline())
    f.seek(0)
    f.write("Priya\n")

# 9. tell() and seek()
with open(file_path, "r") as f:
    print("Position:", f.tell())
    f.read(5)
    print("New Position:", f.tell())
    f.seek(0)
    print("After Seek:", f.readline())

# 10. Binary File
with open("student_data/data.bin", "wb") as f:
    f.write(b"Python Data")

with open("student_data/data.bin", "rb") as f:
    print("Binary:", f.read())

# 11. CSV File
with open("student_data/students.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Name", "Branch"])
    writer.writerow(["Ravi", "CSE"])
    writer.writerow(["Priya", "ECE"])

with open("student_data/students.csv", "r") as f:
    reader = csv.reader(f)
    for row in reader:
        print("CSV:", row)

# 12. JSON File
data = {"name": "Ravi", "marks": 90}

with open("student_data/student.json", "w") as f:
    json.dump(data, f)

with open("student_data/student.json", "r") as f:
    result = json.load(f)
    print("JSON:", result)

# 13. Directory Listing
print("Files:", os.listdir("student_data"))

# 14. Exception Handling
try:
    with open("missing.txt", "r") as f:
        print(f.read())
except FileNotFoundError:
    print("File Not Found")

# 15. File Closing
f = open(file_path, "r")
print("Closed:", f.closed)
f.close()
print("Closed:", f.closed)
