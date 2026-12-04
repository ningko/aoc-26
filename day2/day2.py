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

# part 2
counts = {color: 0 for color in waypoints}
for c in chars:
    counts[c] += 1

current_p2 = 0
total = 0

for _ in range(len(chars)):
    best_color = None
    best_dist = 0
    for color in counts:
        if counts[color] > 0:
            d = (waypoints[color] - current_p2) % 6
            if d == 0:
                d = 6
            if d > best_dist:
                best_dist = d
                best_color = color
    counts[best_color] -= 1
    total += best_dist
    current_p2 = waypoints[best_color]

print(total)