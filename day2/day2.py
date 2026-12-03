with open('./input.txt', 'r') as file:
    chars = list(file.read().strip())

waypoints = {
    'r': 0,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5
}

distance = 0
current = 0

# part 1
for c in chars:
    target = waypoints[c]
    step = (target - current) % 6
    if step == 0:
        step = 6
    distance += step
    current = target

print(distance)