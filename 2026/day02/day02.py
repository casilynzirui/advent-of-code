from collections import Counter

with open("input.txt", "r") as f:
    data = f.read().strip()

# Part 1
waypoint = "roygbv"
position = 0
total = 0

for char in data:
    target = waypoint.index(char)
    distance = target - position

    if distance <= 0:
        distance += 6

    total += distance
    position = target

print(total)

# Part 2
remaining = Counter(data)
print(remaining)

reverse_waypoint = "rvbgyo"
program = ""

for char in reverse_waypoint:
    program += char * remaining[char]

position_2 = 0
total_2 = 0

for char in program:
    target = waypoint.index(char)
    distance_2 = target - position_2

    if distance_2 <= 0:
        distance_2 += 6
    
    total_2 += distance_2
    position_2 = target

print(total_2)