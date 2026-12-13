# Challenge 1: average(numbers)
# def average(numbers):
#     total = 0
#     for i in numbers:
#         total = total + i
#     return total/len(numbers)

# print(average([10, 15, 20]))
# print(average([5, 10, 15, 20, 25, 30, 35]))

# Challenge 2: largest(numbers)
# def largest(numbers):
#     biggest = numbers[0]
#     for i in numbers:
#         if i > biggest:
#             biggest = i
#     return biggest

# print(largest([10, 5, 15, 89]))
# print(largest([-5, -6, -2, -1]))

# Challenge 3: count_even(numbers)
def count_even(numbers):
    count = 0
    for i in numbers:
        if i % 2 == 0:
            count = count + 1
    return count

print(count_even([1, 2, 3, 4, 5, 6]))    