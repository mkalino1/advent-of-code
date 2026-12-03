from common import input_as_string

# Starting position of the robot is 'r'
input = 'r' + input_as_string(__file__)
waypoints = 'roygbv'

total = 0

for i in range(len(input) - 1):
    letter_from = input[i]
    letter_to = input[i + 1]

    index_from = waypoints.index(letter_from)
    index_to = waypoints.index(letter_to)

    if index_from >= index_to:
        index_to += 6

    total += index_to - index_from

print(total)