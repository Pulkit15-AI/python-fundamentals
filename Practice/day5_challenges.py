# Challenge 1: count_passed(marks)
# marks = {"Asha": 78, "Ravi": 89, "Meera":36, "Nick": 85, "Navya":25}

# def count_passed(marks):
#  count = 0
#  for mark in marks.values():
#         if mark >= 50:
#             count = count + 1
#  return count

# print(count_passed(marks))
    
# Challenge 2: count_items(items)

# def count_items(items):
#     result = {}
#     for item in items:
#         if item in result:
#             result[item] = result.get(item) + 1
#         else:
#             result[item] = 1
#     return result

# print(count_items(["a", "b", "c", "a", "b", "c", "a"] ))  

# Challenge 3: all_grades(marks)
marks = {"Asha": 78, "Ravi": 89, "Meera":56, "Nick": 95, "Navya":25}

def all_grades(marks):
    new_marks = {}
    for name, mark in marks.items():
        if mark >= 90:
            new_marks[name] = "A"
        elif mark >= 70:
            new_marks[name] = "B"
        elif mark >= 50:
            new_marks[name] = "C"
        else:
            new_marks[name] = "fail"
    return new_marks

print(all_grades(marks))








