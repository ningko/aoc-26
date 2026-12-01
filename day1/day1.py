import math

with open('./input.txt', 'r') as file:
    arr = [int(line.rstrip('\n')) for line in file]

# part 1
counts = {}
for item in arr:
    counts[item] = counts.get(item, 0) + 1

top_three_ids = sorted(counts, key=counts.get, reverse=True)[:3]

print(math.prod(top_three_ids))