def add_name(names , new_name):
    names.append(new_name)

def remove_name(names, name):
    if name in names:
        names.remove(name)
        return True
    else:
        return False

def show_sorted(names):
    print(sorted(names))

def show_reversed(names):
    print(sorted(names, reverse=True ))

names = ["Pulkit", "Nihar", "Sonia", "Prem", "Oscar"]
print(names)

add_name(names, input("Enter your name: "))

if remove_name(names, input("Enter name to remove: ")):
    print("Removed")
else:
    print("The name was not in the list")

show_sorted(names)
show_reversed(names)
print(len(names))    