from common import input_as_lines

lines = input_as_lines(__file__)

# Make the instructions python compatible. Each 'if' needs to have 'else' in trinary instruction
instructions = [ins + ' else acc' if 'if' in ins else ins for ins in lines]

acc = 2026
for instruction in instructions:
    exec(instruction)

print(acc)