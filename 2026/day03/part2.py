from common import input_as_lines

grid = input_as_lines(__file__)
height = len(grid)
width = len(grid[0])

def count_squares_from_corner(y: int, x: int) -> int:
    squares = 0
    # Look for second corner in right down area (row including, column exluding)
    for n2x in range(x + 1, width):
        for n2y in range(y, height):
            # Vectors to get second, third and fourth corners from base corner
            v2y, v2x = n2y - y, n2x - x
            v3y, v3x = v2y + v2x, v2x - v2y
            v4y, v4x = v2x, -v2y
            # Third and fourth corner
            n3y, n3x = y + v3y, x + v3x
            n4y, n4x = y + v4y, x + v4x

            # If not out of bounds and all corners are trees
            if (
                n3y in range(height) and n3x in range(width) and n4y in range(height) and n4x in range(width) and
                grid[n2y][n2x] == '#' and grid[n3y][n3x] == '#' and grid[n4y][n4x] == '#'
            ):
                squares += 1
    return squares

total_squares = 0
# Try using each tree as a top left corner of a square
for y, line in enumerate(grid):
    for x, char in enumerate(line):
        if char == '#':
            total_squares += count_squares_from_corner(y, x)

print(total_squares)