# Day 2

# Calculate distance traveled 
# Order of waypoints is roygbv - so distance from starting point to o is 1, from starting point to y is 2, etc.


# Calculate waypoint distances from each other. brute force it and I'll figure it out later, I'm tired and dumb

waypoint_distances = {
'r': {
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5,
    'r': 6
     },

'o': {
    'y': 1,
    'g': 2,
    'b': 3,
    'v': 4,
    'r': 5,
    'o': 6
     },

'y': {
    'g': 1,
    'b': 2,
    'v': 3,
    'r': 4,
    'o': 5,
    'y': 6
     },

'g': {
    'b': 1,
    'v': 2,
    'r': 3,
    'o': 4,
    'y': 5,
    'g': 6
     },

'b': {
    'v': 1,
    'r': 2,
    'o': 3,
    'y': 4,
    'g': 5,
    'b': 6
     },

'v': {
    'r': 1,
    'o': 2,
    'y': 3,
    'g': 4,
    'b': 5,
    'v': 6
     }
}

# Import the robot's program
with open("input.txt", "r") as input:
    data = input.read()

# Distance calculating function
def calculating_distance(data):
    total_distance = waypoint_distances['r'].get(data[0])
    print(total_distance)
    for i,x in enumerate(data[:-1]):
        starting_point = x
        set_next = data[i+1]
        print(f'starting: {starting_point} to: {set_next}')
        total_distance += waypoint_distances[starting_point].get(set_next)
        print(total_distance)

# calculating_distance(data)

# Part 2
# Need to reorganize the robot's program so that it travels the max possible distance. 
# Since we start with r, and the furthest point from any point is the same letter, we can try sorting the list with r values first.
# Optimal order would be RVBGYO

## Sort the input data, then re-run the function from part 1.

sort_order = 'rvbgyo'
order_map = {x: i for i, x in enumerate(sort_order)}
sorted_order = sorted(data, key=lambda x: order_map.get(x, float('inf')))
new_program = "".join(sorted_order)

print(new_program)

calculating_distance(new_program)