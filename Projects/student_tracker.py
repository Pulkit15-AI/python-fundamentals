# make a dictionary with 5 students, names as keys and marks as values,like {"Asha": 82, "Ravi": 45....}
# print each students with their marks, using .items() and an f string
# print who passed (mark of 50 or more) and who failed
# print the class average
# ask the student for a new student name and marks,add them to the dictionary,and print the updated average

marks = {"Asha": 82, "Ravi": 45, "Meera": 56, "Sid": 89, "Ridhi": 42 }

for name, mark in marks.items():
    print(f"{name} scored {mark}")

for name, mark in marks.items():
    if mark >= 50:
        print(f"{name} passed")
    else:
        print(f"{name} failed")

average = sum(marks.values()) / len(marks)
print(f"Class average: {average:.1f}")

new_name = input("Enter name of the student: ")
new_marks = int(input("Enter marks of the student: "))
marks[new_name] = new_marks
average = sum(marks.values()) / len(marks)
print(f"Class average: {average:.1f}")

def top_student(marks):
    top_name = list(marks.keys())[0]
    top_mark = marks[top_name]
    for name, mark in marks.items():
        if mark > top_mark:
            top_mark = mark
            top_name = name
    return top_name
print(top_student(marks))