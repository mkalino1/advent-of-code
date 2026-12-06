from common import input_as_lines
from collections import defaultdict, deque

lines = input_as_lines(__file__)

degree = defaultdict(int)
neighbours = defaultdict(list)
deleted_lights = set()

for line in lines:
    source, destinations = line.split('-')
    for destination in destinations.split(','):
        degree[source] += 1
        degree[destination] += 1
        neighbours[source].append(destination)
        neighbours[destination].append(source)

# Corners of the square have degree 2 and should be removed first
removal_queue = deque([key for key in degree if degree[key] == 2])
deleted_lights.update(removal_queue)
current = None

while removal_queue:
    current = removal_queue.popleft()
    for neighbour in neighbours[current]:
        if neighbour in deleted_lights:
            continue
        degree[neighbour] -= 1
        if degree[neighbour] <= 2:
            removal_queue.append(neighbour)
            deleted_lights.add(neighbour)

# The light removed last is the one in the center
print(current)