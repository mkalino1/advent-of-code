from common import input_as_string

input = input_as_string(__file__)
waypoints = 'roygbv'

def countDistance(text):
    total = 0
    for i in range(len(text) - 1):
        letter_from = text[i]
        letter_to = text[i + 1]

        index_from = waypoints.index(letter_from)
        index_to = waypoints.index(letter_to)

        if index_from >= index_to:
            index_to += 6

        total += index_to - index_from
    return total


# Each not unique letter will simply add 6 to total score
unique_letters = set(input)
precomputed = (len(input) - len(unique_letters)) * 6

# Sort unique letters using reverse waypoints ordering (r->v->b->g->y->o) to maximize distance
reordered = 'r'
for i in range(len(waypoints)):
    target_index = (6 - i) % 6
    if waypoints[target_index] in unique_letters:
        reordered += waypoints[target_index]

print(precomputed + countDistance(reordered))