from itertools import combinations

with open("input.txt", "r") as f:
    data = f.read().strip().splitlines()

# Part 1
rows = len(data)
cols = len(data[0])
total = 0

for row in range(rows):
    for col in range(cols):
        if data[row][col] == "#":
            for size in range(1, min(rows - row, cols - col)):
                if (data[row][col + size] == "#" and data[row + size][col] == "#" and data[row + size][col + size] == "#"):
                    total += 1

print(total)

# Part 2
trees_2 = set()
total_2 = 0

for row_2 in range(rows):
    for col_2 in range(cols):
        if data[row_2][col_2] == "#":
            trees_2.add((row_2, col_2))

for a, b in combinations(trees_2, 2):
    r1, c1 = a
    r2, c2 = b

    dr = r2 - r1
    dc = c2 - c1

    for new_dr, new_dc in [(dc, -dr), (-dc, dr)]:
        c = (r2 + new_dr, c2 + new_dc)
        d = (r1 + new_dr, c1 + new_dc)

        if c in trees_2 and d in trees_2:
            total_2 += 1

print(total_2 // 4)