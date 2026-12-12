from collections import deque
from heapq import heappop, heappush
from common import input_as_regions

DIRS = ((-1, 0), (0, 1), (1, 0), (0, -1))

def find_positions(region):
    starts = []
    shelters = []
    for y, line in enumerate(region):
        for x, char in enumerate(line):
            if char == '@':
                starts.append((y, x))
            elif char == 'S':
                shelters.append((y, x))
    return tuple(starts), tuple(shelters)

def save_distances_from_shelter(shelter, region, distances):
    sy, sx = shelter
    visited = {shelter}
    queue = deque([(sy, sx, 0)])
    while queue:
        y, x, steps = queue.popleft()
        distances[y][x] = steps
        for dy, dx in DIRS:
            ny, nx = y + dy, x + dx
            if region[ny][nx] == '#' or (ny, nx) in visited:
                continue
            queue.append((ny, nx, steps + 1))
            visited.add((ny, nx))

def precompute_region(grid):
    starts, shelters = find_positions(grid)
    distances_from_shelter = [[0] * len(line) for line in grid]
    for shelter in shelters:
        save_distances_from_shelter(shelter, grid, distances_from_shelter)
    return grid, starts, distances_from_shelter

# Precomputed regions: (grid, initial robot positions, saved distance from shelter)
regions = [precompute_region(region) for region in input_as_regions(__file__)]

def is_solved(grid, positions):
    return all(grid[y][x] == 'S' for y, x in positions)

def heuristic(positions, distances, steps = 0):
    # Heuristic is biggest distance to shelter for any robot + steps. This estimate is always smaller or equal of actual value, so A* is mathematically valid
    return max(distances[y][x] for y, x in positions) + steps

def broadcast_region(region_data):
    grid, start_positions, distances = region_data
    visited_states = {start_positions}
    heap = [(heuristic(start_positions, distances), 0, start_positions)]

    while heap:
        _, steps, positions = heappop(heap)
        if is_solved(grid, positions):
            return steps
        for dy, dx in DIRS:
            new_positions = list(positions)
            for robot_idx, (y, x) in enumerate(positions):
                ny, nx = y + dy, x + dx
                if grid[ny][nx] != '#':
                    new_positions[robot_idx] = (ny, nx)
            new_positions = tuple(new_positions)
            if new_positions not in visited_states:
                new_steps = steps + 1
                new_heuristic = heuristic(new_positions, distances, new_steps)
                heappush(heap, (new_heuristic, new_steps, new_positions))
                visited_states.add(new_positions)

total = 1
for region_data in regions:
    region_cost = broadcast_region(region_data)
    total *= region_cost

print(total)
