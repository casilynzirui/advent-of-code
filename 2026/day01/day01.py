from collections import Counter
from math import prod

with open("input.txt", "r") as f:
    numbers = list(map(int, f.read().split()))

# Part 1
top_three = Counter(numbers).most_common(3)
print(top_three)

result1 = prod(num for num, count in top_three)
print(result1)

# Part 2
bot_three = Counter(numbers).most_common()[:-4:-1]
print(bot_three)

result2 = prod(num for num, count in bot_three)
print(result2)