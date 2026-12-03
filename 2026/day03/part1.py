from common import input_as_lines

lines = input_as_lines(__file__)
height = len(lines)
width = len(lines[0])

def count_squares_from_corner(y: int, x: int) -> int:
    squares = 0
    # Check each possible side length
    for side in range(1, min(height - y, width - x)):
        if lines[y][x + side] == '#' and lines[y + side][x] == '#' and lines[y + side][x + side] == '#':
            squares += 1
    return squares

total_squares = 0
# Try using each tree as a top left corner of a square
for y, line in enumerate(lines):
    for x, char in enumerate(line):
        if char == '#':
            total_squares += count_squares_from_corner(y, x)

print(total_squares)