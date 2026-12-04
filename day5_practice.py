#Example 1: create and read
student = {"name": "Asha", "age": 19, "marks": 82}
print(student)
print(student["name"])
print(len(student))

# # Example 2: add,change,delete
# student["city"] = "Guwahati"  # add a new pair
# student["marks"] = 90         # change an existing value
# del student["age"]            # delete a pair
# print(student)

# # Example 3: check a key
# print("name" in student)
# print("phone" in student)

# # Example 4: get() is the safe lookup
# print(student.get("phone"))   # None , no crash
# print(student.get("phone", "not found"))

# Example 5: loop through a dictionary
marks = {"Asha": 82 , "Ravi": 45, "Meera": 67 }

for name in marks:
    print(name)
for value in marks.values():
    print(value)

for name, mark in marks.items():
    print(f"{name} scored {mark}")

# Example 6: keys and values as lists
print(list(marks.keys()))
print(list(marks.values()))
print(sum(marks.values()))

# Errors
# print(student["phone"])  # key isn't there

# values = {"a": 1, "a": 2} # gives only the second value
# print(values)  

# print(student["phone"])        # crashes with KeyError, because "phone" isn't in the dictionary
print(student.get("phone"))      # prints None, no crash
# [] crashes on a missing key (KeyError), but .get() returns None, so it's the safe way to look something up


