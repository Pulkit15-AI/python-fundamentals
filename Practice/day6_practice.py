# Example 1:indexing and slicing
# word = "Python"
# print(word[0])      # p
# print(word[-1])     # n
# print(word[0:3])    # Pyt (stops before 3)
# print(word[2:])     # thon
# print(word[:2])     # Py
# print(len(word))    # 6

# Example 2:case and cleaning
# text = "  Hello World  "
# print(text.upper())
# print(text.lower())
# print(text.strip())         # removes spaces at both ends
# print(text.replace("World", "Python"))

# Example 3:checking parts of a string
# print("Hello".startswith("He"))  # True
# print("Hello".endswith("lo"))    # True
# print("ell" in "Hello")          # True

# Example 4:split and join
# sentence = "i am learning python"
# words = sentence.split()
# print(words)              # a list of words
# print(" ".join(words))    # back to one string
# print("-".join(words))

# Example 5:checking characters
# print("7".isdigit())    # True
# print("a".isalpha())    # True
# print("A".isupper())    # True
# print("a".islower())    # True
# print("hello".isalpha())  # True

# Example 6:looping through a string
# for ch in "Hello":
#     print(ch)

# Example 7:formatting
# name = "Pulkit"
# score = 87.456
# print(f"{name} scored {score:.1f}")  # 87.5
# print(f"{name:>10}")                 # right aligned in 10 spaces

# Errors 
word = "Python"

word[0] = "J" # can't change if the string is already made
print(word[10]) # index out of range
print("5" + 5)  # mixing text and number
