# Day 1, Part 1!

## Identify the 3 most common IDs in the list. Next, multiply the 3 IDs together.

# Process
## Sort the list of IDs
## Create a dictionary for the IDs and their occurrences
## Iterate through the IDs: on row 1, enter the ID into the dictionary with occurrences = 1.
## On the next row, if the ID matches the previous row, +1 to the occurrences.
## On the next row, if the ID does not match the previous row, create a new dictionary entry with this ID etc.

# Import dependencies & the data
import math
with open("input.txt", "r") as input:
    data = input.read().split('\n')

# Sort the list
data.sort()

# Create the dictionary
ID_occurrences = {}

# Create a function to iterate through the data and populate the ID/occurrences dictionary
def find_occurrences(data):
    for i in data:
        ID_occurrences.setdefault(i, 0)
        if i in ID_occurrences:
            ID_occurrences[i] += 1
        else: 
            continue
        # print(ID_occurrences)

    top_occurrences = sorted(ID_occurrences, key=ID_occurrences.get, reverse=True)[:3]
    least_occurrences = sorted(ID_occurrences, key=ID_occurrences.get)[:3]
    print(f"Top occurrences: {top_occurrences} /n Least occurring: {least_occurrences}")

    solution = [int(x) for x in top_occurrences]
    part_two = [int(x) for x in least_occurrences]
    print(math.prod(part_two))

find_occurrences(data)
        
