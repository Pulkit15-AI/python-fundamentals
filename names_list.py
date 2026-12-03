# start with a list of 5 names
# print the list
# ask the user for name, add it to the end
# ask for a name to remove. Use if name i names: so the program does not crash if the name is not there, and print a friendly message instead
# print the list sorted A to Z
# print the list reversed
# print how many names are in the list

names = ["Pulkit", "Nihar", "Sonia", "Prem", "Oscar"]
print(names)
user_name = input("Enter your name: ")
names.append(user_name)
name = input("Enter name to remove: ")
if name in names:
    names.remove(name)
else:
    print("The name was not in the list")
print(sorted(names))
print(sorted(names, reverse = True))
print(len(names))