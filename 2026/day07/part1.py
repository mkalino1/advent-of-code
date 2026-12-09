from common import input_as_lines
from collections import defaultdict, deque

lines = input_as_lines(__file__)

positions = dict()
triggers = defaultdict(list)

def between_rule_factory(center, a, b):
    def between_rule():
        # Between rule can be solved only if two of three bindings already settled
        if sum([el in positions for el in [center, a, b]]) != 2:
            return

        if center in positions:
            settled, missing = a, b
            if missing in positions:
                missing, settled = settled, missing
            cx, cy = positions[center]
            sx, sy = positions[settled]
            dx, dy = cx - sx, cy - sy
            positions[missing] = (cx + dx, cy + dy)
            return missing

        ax, ay = positions[a]
        bx, by = positions[b]
        positions[center] = ((ax + bx) // 2, (ay + by) // 2)
        return center

    return between_rule

def move_rule_factory(source, destination, dx, dy):
    def move_rule():
        # Move rule can be solved only if one of two bindings already settled
        if sum([el in positions for el in [source, destination]]) != 1:
            return

        if source in positions:
            x, y = positions[source]
            positions[destination] = (x + dx, y + dy)
            return destination

        x, y = positions[destination]
        positions[source] = (x - dx, y - dy)
        return source

    return move_rule

# Parse input lines, settle base bindings and link triggers to rules
for line in lines:
    if 'is at' in line:
        origin, rest = line.split(' is at ')
        a, b = rest.split(',')

        positions[origin] = (int(a), int(b))

    elif 'is between' in line:
        origin, rest = line.split(' is between ')
        a, b = rest.split(' and ')

        between_rule = between_rule_factory(origin, a, b)
        triggers[a].append(between_rule)
        triggers[b].append(between_rule)
        triggers[origin].append(between_rule)

    else:
        destination, rest = line.split(' is ')
        vector, source = rest.split(' from ')
        dx, dy = [int(el) for el in vector.split(',')]

        move_rule = move_rule_factory(source, destination, dx, dy)
        triggers[source].append(move_rule)
        triggers[destination].append(move_rule)

# Each settled binding triggers linked rules. Starting from base bindings
queue = deque(positions)
while queue:
    current = queue.popleft()
    for triggered_rule in triggers[current]:
        settled = triggered_rule()
        if settled:
            queue.append(settled)

print(*positions['SHOVEL'], sep=',')