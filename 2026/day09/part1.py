from common import input_as_lines
from collections import deque

# Extend the grid with '#' padding
grid = [list('#' + line + '#') for line in input_as_lines(__file__)]
width = len(grid[0])
grid.insert(0, ['#'] * width)
grid.append(['#'] * width)
height = len(grid)

DIRS = [(-1, 0), (0, 1), (1, 0), (0, -1)]
# Each trace has open or closed ends in top/right/bottom/left order
TRACE_TO_OPENINGS = {
    '|': ('o', 'c', 'o', 'c'),
    '-': ('c', 'o', 'c', 'o'),
    'F': ('c', 'o', 'o', 'c'),
    '7': ('c', 'c', 'o', 'o'),
    'L': ('o', 'o', 'c', 'c'),
    'J': ('o', 'c', 'c', 'o')
}
OPENINGS_TO_TRACE = {v: k for k, v in TRACE_TO_OPENINGS.items()}
TILE_TO_COST = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13
}

def weighted_cost(y, x, trace):
    factor = 1 + (y - 1) + (x - 1) * 1000
    return TILE_TO_COST[trace] * factor

total_cost = 0

def settle_trace(y, x):
    global total_cost
    openings = []
    for dir_index, (dy, dx) in enumerate(DIRS):
        opposite_direction = (dir_index + 2) % 4
        neighbour = grid[y + dy][x + dx]
        if neighbour == '#':
            openings.append('c')
        elif neighbour == '.':
            openings.append('?')
        else:
            openings.append(TRACE_TO_OPENINGS[neighbour][opposite_direction])

    if openings.count('c') == 2:
        openings = ['o' if el == '?' else el for el in openings]
    elif openings.count('o') == 2:
        openings = ['c' if el == '?' else el for el in openings]
    else:
        return False

    grid[y][x] = OPENINGS_TO_TRACE[tuple(openings)]
    total_cost += weighted_cost(y, x, grid[y][x])
    return True

# Seed the candidate queue with the four corners
queue = deque([(1, 1), (1, width - 2), (height - 2, 1), (height - 2, width - 2)])
for y, line in enumerate(grid):
    for x, char in enumerate(line):
        # Add neighbors of every non-empty interior cell as candidates
        if char != '.' and y not in (0, height - 1) and x not in (0, width - 1):
            if char != '#':
                total_cost += weighted_cost(y, x, char)
            queue.extend([(y + dy, x + dx) for dy, dx in DIRS])

# Process candidates until no more tiles can be inferred
while queue:
    y, x = queue.popleft()
    if grid[y][x] != '.' or not settle_trace(y, x):
        continue
    queue.extend([(y + dy, x + dx) for dy, dx in DIRS])

print(total_cost)