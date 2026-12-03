"""
This time, you'll need to identify the three least common IDs in the list. 
In the example list above, the three least common IDs are 45, 78, and 55; 
these multiply together to produce 193050.

Analyze your list of IDs again. 
What do you get if you multiply together the three IDs which appear least often?
"""

from collections import Counter
from math import prod

with open("input.txt", "r") as f:
    numbers = list(map(int, f.read().split()))

bot_three = Counter(numbers).most_common()[:-4:-1]

print(bot_three)

result = prod(num for num, count in bot_three)

print(result)