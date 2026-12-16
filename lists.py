
fruits = ["Apple", "Banana", "Mango", "Orange"]
print("Original List:", fruits)

print("First Element:", fruits[0])
print("Last Element:", fruits[-1])

fruits.append("Grapes")
print("After Append:", fruits)

fruits.insert(1, "Pineapple")
print("After Insert:", fruits)

fruits.pop(2)
print("After Pop:", fruits)

numbers = [1, 2, 3, 4, 5]
squares = [x * x for x in numbers]
print("List Comprehension (Squares):", squares)

fruits.sort()
print("After Sorting:", fruits)

fruits.extend(["Kiwi", "Papaya"])
print("After Extend:", fruits)

fruits.remove("Kiwi")
print("After Remove:", fruits)

temp = [10, 20, 30]
temp.clear()
print("After Clear:", temp)

print("Index of Mango:", fruits.index("Mango"))

sample = ["Apple", "Banana", "Apple", "Mango", "Apple"]
print("Count of Apple:", sample.count("Apple"))

fruits.reverse()
print("After Reverse:", fruits)

new_fruits = fruits.copy()
print("Copied List:", new_fruits)
