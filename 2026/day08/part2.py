from common import input_as_lines

lines = input_as_lines(__file__)

seed = lines[0].replace("Seed: ", "")
password_index = int(lines[1].replace("Password start: ", "")) + 100000000000000 - 1
password_length = int(lines[2].replace("Password length: ", ""))

def triangular_number(number: int) -> int:
    return number * (number + 1) // 2

# Left index of the last range needed to be fully rendered in base sequence to create tail sequence
base_left = 1
while len(seed) + triangular_number(base_left) < password_index:
    base_left += 1
base_right = base_left * 2

# Build base sequence only up to right index of last needed range
base_sequence = seed
step = 0
while len(base_sequence) <= base_right:
    base_sequence += base_sequence[step : step + step + 1][::-1]
    step += 1

# Build tail sequence
tail_sequence = base_sequence[base_left : base_right + 1][::-1]
tail_start_index = len(seed) + triangular_number(base_left)
tail_offset = password_index - tail_start_index + 1

print(tail_sequence[tail_offset : tail_offset + password_length])
