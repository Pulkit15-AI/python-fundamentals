# Example-1: creating and reading
# names = ["Asha", "Ravi", "Meera"]
# print(names)
# print(names[0])      # first item (counting starts at 0)
# print(names[-1])     # last item
# print(len(names))    # how many items

# Example-2: slicing
# numbers = [10, 20, 30, 40, 50]
# print(numbers[1:4])  # [20, 30, 40]  (stops before 4)
# print(numbers[:2])   # [10, 20]
# print(numbers[2:])   # [30, 40, 50]

# Example-3 changing,adding,removing
# names = ["Asha", "Ravi", "Meera"]
# names[0] = "Anil"      # replace
# names.append("Zoya")   # add to the end  
# names.insert(1, "Kabir")  # add at position 1
# names.remove("Ravi")   # remove by value
# last = names.pop()     # remove and give back the last item
# print(names)
# print(last)

# Example-4 sorting and reversing
# nums = [30, 5, 18, 12]
# nums.sort()
# print(nums)
# nums.reverse()
# print(nums)
# print(sorted([30, 5, 18, 12]))  # makes a new sorted list

# Example-5 checking and looping
# names = ["Asha", "Ravi", "Meera"]

# print("Ravi" in names)  # True
# print("Tom" in names)   # False

# for name in names:
#     print(name)

# for i in range(len(names)):
#     print(i, names[i])

# Example-6 tuples
# point = (3,4)
# print(point[0])
# x , y = point  # unpacking
# print(x, y)

#-Error 1:
# print(names[10])  # list index put of range
# print(names.remove("Tom"))   # not in the list
# point[0] = 10
# print(point) # 'tuple' objeect does not support item assignment