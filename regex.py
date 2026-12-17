import re

text = "Ravi scored 90 marks in Python. Ravi scored 85 in Java."

# 1. match()
result = re.match("Ravi", text)
print("Match:", result.group())

# 2. search()
result = re.search("Python", text)
print("Search:", result.group())

# 3. fullmatch()
result = re.fullmatch(r"\d{10}", "9876543210")
print("Full Match:", bool(result))

# 4. findall()
result = re.findall(r"\d+", text)
print("Find All:", result)

# 5. finditer()
result = re.finditer("Ravi", text)

for match in result:
    print("Find Iter:", match.group(), match.start())

# 6. sub()
result = re.sub("Ravi", "Priya", text)
print("Substitution:", result)

# 7. split()
result = re.split(r"\s+", text)
print("Split:", result)

# 8. compile()
pattern = re.compile(r"\d+")
print("Compiled:", pattern.findall(text))

# 9. Character Classes
print("Letters:", re.findall(r"[A-Za-z]+", text))
print("Digits:", re.findall(r"[0-9]+", text))

# 10. Quantifiers
print("Two Digits:", re.findall(r"\d{2}", text))
print("One or More:", re.findall(r"\d+", text))

# 11. Groups
result = re.search(r"(\w+) scored (\d+)", text)

print("Name:", result.group(1))
print("Marks:", result.group(2))

# 12. Anchors
print("Starts with Ravi:", bool(re.search(r"^Ravi", text)))
print("Ends with Java:", bool(re.search(r"Java\.$", text)))

# 13. Flags
result = re.search("python", text, re.IGNORECASE)
print("Ignore Case:", result.group())

# 14. Validation
email = "student@gmail.com"

pattern = r"^[\w.-]+@[\w.-]+\.[A-Za-z]{2,}$"

if re.fullmatch(pattern, email):
    print("Valid Email")
else:
    print("Invalid Email")
