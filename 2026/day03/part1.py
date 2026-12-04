from common import input_as_lines

grid = input_as_lines(__file__)
height = len(grid)
width = len(grid[0])

def count_squares_from_corner(y: int, x: int) -> int:
    squares = 0
    # Check each possible side length
    for side in range(1, min(height - y, width - x)):
        if grid[y][x + side] == '#' and grid[y + side][x] == '#' and grid[y + side][x + side] == '#':
            squares += 1
    return squares

total_squares = 0
# Try using each tree as a top left corner of a square
for y, line in enumerate(grid):
    for x, char in enumerate(line):
        if char == '#':
            total_squares += count_squares_from_corner(y, x)

print(total_squares)