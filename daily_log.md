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