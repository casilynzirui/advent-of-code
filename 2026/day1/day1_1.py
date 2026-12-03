"""
In this list, the three most common IDs are 76, 57, and 43. 
Surely, these are the IDs for the gizmos, contraptions, and apparatuses! 
(Multiplying these IDs together gives 186276.)

Analyze your list of IDs. 
What do you get if you multiply together the three IDs which appear most often?
"""

from collections import Counter
from math import prod

with open("input.txt", "r") as f:
    numbers = list(map(int, f.read().split()))

top_three = Counter(numbers).most_common(3)

print(top_three)

result = prod(num for num, count in top_three)

print(result)