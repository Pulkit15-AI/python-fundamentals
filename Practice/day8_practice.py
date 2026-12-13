# Example 1:write a file
# with open("notes.txt", "w") as f:
#     f.write("hello file\n")
#     f.write("second line\n")

# # Example 2:read all of it
# with open("notes.txt", "r") as f:
#     text = f.read()
#     print(text)

# # Example 3:read line by line
# with open("notes.txt", "r") as f:
#     for line in f:
#         print(line.strip())

# # Example 4:append
# with open("notes.txt", "a") as f:
#     f.write("Third line\n")

# # Example 6:read into a list
# with open("notes.txt", "r") as f:
#     lines = f.readlines()
# print(lines)
# print(len(lines))

# # Errors
# with open("missing.txt", "r") as f:
#     text = f.read()      # file not found

with open("notes.txt", "w") as f:
    text = f.read()
    print(text)      # not readable