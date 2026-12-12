from common import input_as_regions
from collections import deque

regions = input_as_regions(__file__)

DIRS = ((-1, 0), (0, 1), (1, 0), (0, -1))

start_positions = [[] for _ in regions]
for region_idx, region in enumerate(regions):
    for y, line in enumerate(region):
        for x, char in enumerate(line):
            if char == '@':
                start_positions[region_idx].append((y, x))

def count_robot_steps(sy, sx, region):
    visited = {(sy, sx)}
    queue = deque([(sy, sx, 0)])
    while queue:
        y, x, steps = queue.popleft()
        for dy, dx in DIRS:
            ny, nx = y + dy, x + dx
            if region[ny][nx] == '#' or (ny, nx) in visited:
                continue
            elif region[ny][nx] == 'S':
                return steps + 1
            queue.append((ny, nx, steps + 1))
            visited.add((ny, nx))

total = 1
for region_idx, region in enumerate(regions):
    region_cost = 0
    for sy, sx in start_positions[region_idx]:
        steps = count_robot_steps(sy, sx, region)
        region_cost += steps
    total *= region_cost

print(total)
        
