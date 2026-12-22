from common import input_as_lines
from collections import deque
from sys import setrecursionlimit

setrecursionlimit(2000)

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
TRACE_TO_COST = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13
}

def get_available_openings(y, x):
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
    return openings

def infer_missing_trace(y, x):
    openings = get_available_openings(y, x)

    if openings.count('c') == 2:
        openings = ['o' if side == '?' else side for side in openings]
    elif openings.count('o') == 2:
        openings = ['c' if side == '?' else side for side in openings]
    else:
        return False

    grid[y][x] = OPENINGS_TO_TRACE[tuple(openings)]
    return True

# Seed the candidate queue with the four corners and neighbors of every non-empty interior cell
queue = deque([(1, 1), (1, width - 2), (height - 2, 1), (height - 2, width - 2)])
for y, line in enumerate(grid):
    for x, char in enumerate(line):
        if char != '.' and y not in (0, height - 1) and x not in (0, width - 1):
            queue.extend([(y + dy, x + dx) for dy, dx in DIRS])

# Process candidates until no more traces can be inferred
while queue:
    y, x = queue.popleft()
    if grid[y][x] != '.' or not infer_missing_trace(y, x):
        continue
    queue.extend([(y + dy, x + dx) for dy, dx in DIRS])

# Collect all ramaining gaps left after inferring
gaps = [(y, x) for y, line in enumerate(grid) for x, char in enumerate(line) if char == '.']

def spill_component_on_map(sy, sx, component_id):
    queue = deque([(sy, sx)])
    while queue:
        y, x = queue.popleft()
        components[y][x] = component_id
        slots = TRACE_TO_OPENINGS[grid[y][x]]
        for direction in range(4):
            dy, dx = DIRS[direction]
            if slots[direction] == 'o' and grid[y + dy][x + dx] != '.' and components[y + dy][x + dx] == 0:
                queue.append((y + dy, x + dx))

# Build a component_id 2D map for each inferred connected trace and each gap
component_count = 0
components = [[0] * width for _ in range(height)]
for y, line in enumerate(grid):
    for x, char in enumerate(line):
        if char not in ('.', '#') and components[y][x] == 0:
            component_count += 1
            spill_component_on_map(y, x, component_count)
for y, x in gaps:
    component_count += 1
    components[y][x] = component_count


def can_trace_be_placed(y, x, trace):
    available_slots = get_available_openings(y, x)
    trace_slots = TRACE_TO_OPENINGS[trace]
    for i in range(4):
        if available_slots[i] not in (trace_slots[i], '?'):
            return False
    return True

# Union find: each leader represents a coalition of component_ids. Each component starts as its own leader
leaders = list(range(component_count + 1))
def find_leader(element):
    if leaders[element] == element:
        return element
    leaders[element] = find_leader(leaders[element])
    return leaders[element]

def union_components(y, x, trace):
    """Return true if placing this trace closes the loop"""
    for idx, (dy, dx) in enumerate(DIRS):
        ny, nx = y + dy, x + dx
        if TRACE_TO_OPENINGS[trace][idx] != 'o' or grid[ny][nx] == '.':
            continue
        a = find_leader(components[y][x])
        b = find_leader(components[ny][nx])
        if a == b:
            return True
        leaders[a] = b
    return False

def fill_missing_traces(gap_index):
    """Return true if solution found"""
    global leaders
    if gap_index >= len(gaps):
        return False
    y, x = gaps[gap_index]

    for trace in TRACE_TO_OPENINGS:
        if not can_trace_be_placed(y, x, trace):
            continue

        # Temporarily place the trace and union its connected neighboring components
        grid[y][x] = trace
        old_leaders = leaders[:]
        closes_loop = union_components(y, x, trace)

        # Recursively check if can complete placements for next gaps after this state change
        if not closes_loop:
            if fill_missing_traces(gap_index + 1):
                return True
        elif gap_index == len(gaps) - 1:
            return True  # The last gap closes the one big single loop

        # Undo the placed trace: this branch did not lead to a solution
        grid[y][x] = '.'
        leaders = old_leaders

fill_missing_traces(0)

print(sum(
    TRACE_TO_COST[c] * (y + (x - 1) * 1000)
    for y, line in enumerate(grid)
    for x, c in enumerate(line) if c in TRACE_TO_COST
))
