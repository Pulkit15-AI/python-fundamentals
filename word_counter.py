# open sample.txt and read it
# make everything lowercase and split it into words
# count how many times each word appears, using a dictionary (the same idea as your count_items)
# print each word with its count
# print the 5 most common words

import os

def count_words(text):
    result = {}
    for word in text.lower().split():
        word = word.strip(".,!?;:\"'()")
        if word == "":
            continue
        result[word] = result.get(word, 0) + 1
    return result

filename = input("Enter your filename: ")
if os.path.exists(filename):
    with open(filename, "r") as f:
        text = f.read()
    counts = count_words(text)
    for word, n in counts.items():
        print(f"{word}: {n}")
    top5 = sorted(counts.items(), key=lambda x: x[1], reverse=True)[:5]
    print(top5)
else:
    print("File does not exist")