from common import input_as_blocks
from collections import deque
from heapq import heappop, heappush

blocks = input_as_blocks(__file__)

SIZE = len(blocks[2])
HALF_SIZE = SIZE // 2
DIRS = ((-1, 0), (0, 1), (1, 0), (0, -1))
ENTRY_POINTS = ((0, HALF_SIZE), (HALF_SIZE, SIZE - 1), (SIZE - 1, HALF_SIZE), (HALF_SIZE, 0))
TARGET_DEPTH = 9

# Layout of each recursive room from puzzle input, indexed by room name
recursive_boards = dict()
# Matrices built bottom-up: matrix[depth][room_name][dir_start][dir_end] gives distance. Depth 0 means mundane mode
distance_matrices = [dict() for _ in range(TARGET_DEPTH + 1)]

def load_regions():
    for i in range(0, len(blocks), 3):
        room_name = [el for el in blocks[i] if el][0].replace('Room "', '').replace('":', '')
        recursive_board = blocks[i+1]
        mundane = blocks[i+2]
        distance_matrices[0][room_name] = distance_matrix_in_mundane(mundane)
        recursive_boards[room_name] = recursive_board

def distance_in_mundane(mundane_board: list[str], dir_start: int, dir_end: int) -> int:
    start = ENTRY_POINTS[dir_start]
    end = ENTRY_POINTS[dir_end]

    queue = deque([(start[0], start[1], 1)])
    visited = {start}
    while queue:
        y, x, steps = queue.popleft()
        if (y, x) == end:
            return steps
        for dy, dx in DIRS:
            ny, nx = y + dy, x + dx
            if not ny in range(SIZE) or not nx in range(SIZE) or (ny, nx) in visited or mundane_board[ny][nx] != '.':
                continue
            queue.append((ny, nx, steps + 1))
            visited.add((ny, nx))

def distance_matrix_in_mundane(mundane_board: list[str]) -> list[list[int]]:
    distance_matrix = [[float('inf')] * 4 for _ in range(4)]
    for i in range(4):
        for j in range(i, 4):
            if i == j:
                continue
            distance = distance_in_mundane(mundane_board, i, j)
            if distance:
                distance_matrix[i][j] = distance
                distance_matrix[j][i] = distance
    return distance_matrix

def distance_in_recursive(recursive_board, dir_start: int, dir_end: int, depth: int):
    start = ENTRY_POINTS[dir_start]
    end = ENTRY_POINTS[dir_end]

    # Queue state is: (distance, y, x, previous direction)
    heap = [(0, start[0], start[1], dir_start)]
    while heap:
        distance, y, x, dir_from = heappop(heap)
        distance_matrix = distance_matrices[depth][recursive_board[y][x]]
        if (y, x) == end:
            return distance + distance_matrix[dir_from][dir_end]

        for dir_to, (dy, dx) in enumerate(DIRS):
            if dir_to == dir_from:
                continue
            ny, nx = y + dy, x + dx
            distance_delta = distance_matrix[dir_from][dir_to]
            if not ny in range(SIZE) or not nx in range(SIZE) or distance_delta == float('inf'):
                continue
            opposite_dir = (dir_to + 2) % 4
            heappush(heap, (distance + distance_delta, ny, nx, opposite_dir))

def distance_matrix_in_recursive(recursive_board: list[str], depth: int) -> list[list[int]]:
    distance_matrix = [[float('inf')] * 4 for _ in range(4)]
    for i in range(4):
        for j in range(i, 4):
            if i == j:
                continue
            distance = distance_in_recursive(recursive_board, i, j, depth)
            if distance:
                distance_matrix[i][j] = distance
                distance_matrix[j][i] = distance
    return distance_matrix

load_regions()
for i in range(TARGET_DEPTH):
    for room_name, recursive_board in recursive_boards.items():
        distance_matrix = distance_matrix_in_recursive(recursive_board, i)
        distance_matrices[i+1][room_name] = distance_matrix

print(distance_matrices[TARGET_DEPTH]['T'][3][1] - 1)
