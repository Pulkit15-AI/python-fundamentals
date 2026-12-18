# Daily Log

## Day 1
- Learned: variables, types, input(), f-strings, and how to push to GitHub
- Confused me: why input() returns text instead of a number
- First thing tomorrow: if/else and loops

## Day 2
- Learned: if/elif/else, while and for loops, break/continue, and built a number guessing game with a guess limit
- Confused me: where to put the attempts counter, and why won = False should go before the loop
- First thing tomorrow: functions with def and return
- Posted: first LinkedIn post about my number guessing game

## Day 3
- Learned: def, parameters, return vs print, and rewrote the guessing game with 3 functions
- Confused me: why add(3, 4) gave None when i used print instead of return
- First thing tomorrow: lists and tuples
- Watched: 3Blue1Brown ep 1. a neuron is individual processing unit and a layer is group of neurons

## Day 4
- Learned: lists and tuples, how to add, remove, sort, and reverse items, and how to write list functions like average, largest, and count_even
- Confused me: print(names.reverse()) printed None, because reverse() changes the list in place and returns nothing. also sorted(names) doesn't change the original list, so reversing the original gave the wrong order
- First thing tomorrow: dictionaries
- Watched:3Blue1Brown ep 2. cost = average error over all training data. learning = finding weights that minimize the cost. the gradient shows the steepest uphill direction, so the network steps the opposite way, repeatedly (gradient descent).

## Day 5
- Learned: dictionaries (key/value pairs, .items(), .values(), .get()), built a student marks tracker and wrote functions that return dictionaries
- Confused me: count_items. i tried to use one counter variable, but a dictionary has to hold a separate count for each item. also an else attached to a for loop doesn't run per item
- First thing tomorrow: strings
- Watched: 3Blue1Brown ep 3. backpropagation computes the gradient of the cost. each weight and bias is nudged in proportion to its effect, and mini-batches approximate the gradient to train faster.

## Day 6
- Learned: string methods (slicing, upper/lower, strip, split, isdigit, isupper, isalnum), looping through a string, and built a password strength checker as a function
- Confused me: i put the length check inside the character loop, so an empty password crashed with a KeyError. checks that don't depend on each character belong outside the loop
- First thing tomorrow: rest day, then files in week 2
- Posted: first weekly LinkedIn post about what i built this week

## Day 8
- Learned: reading and writing text files (r, w, a, with open), a word frequency counter, a contact book with functions and a menu loop, and linear algebra chapter 1 (vectors)
- Confused me: where to start building the contact book. building one function at a time and testing each before moving on helped. also my filename check only accepted "sample.txt", and punctuation stayed attached to words in the word counter
- First thing tomorrow: CSV files
- Watched: 3Blue1Brown linear algebra ch 1. in physics a vector is an arrow, in CS an ordered list of numbers, in maths anything you can add and scale. vectors are added tip to tail, and scaling stretches, squishes, or reverses them.

## Day 9
- Learned: CSV files with csv.reader, DictReader and DictWriter. csv.reader returns each row as a list of strings, DictReader uses the header as dictionary keys, and int(row["score"]) is needed before doing maths. Built csv_stats.py to write summary.csv with each subject's average, minimum and maximum, plus a toppers.csv exercise that keeps tied top scorers.
- Confused me: remembering that every field read from CSV is text until converted, and handling the Physics tie instead of keeping only the first topper.
- First thing tomorrow: try / except / else / finally, raising my own errors, and hardening csv_stats.py against missing files and bad rows