from common import input_as_lines

lines = input_as_lines(__file__)

seed = lines[0].replace('Seed: ', '')
password_index = int(lines[1].replace('Password start: ', '')) - 1
password_len = int(lines[2].replace('Password length: ', ''))

sequence = seed
step = 0
while len(sequence) < password_index + password_len:
    sequence += sequence[step: step + step + 1][::-1]
    step += 1

print(sequence[password_index: password_index + password_len])