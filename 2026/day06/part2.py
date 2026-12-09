from common import input_as_lines
from collections import defaultdict, deque

lines = input_as_lines(__file__)

neighbours = defaultdict(list)
for line in lines:
    source, destinations = line.split('-')
    for dest in destinations.split(','):
        neighbours[source].append(dest)
        neighbours[dest].append(source)

def manhattan_distance_with_wave(source, dest):
    visited = set([source])
    dist = 0
    found = False
    queue = deque([source])
    while True:
        next_wave = []
        while queue:
            current = queue.popleft()
            for neigh in [el for el in neighbours[current] if not el in visited]:
                next_wave.append(neigh)
                visited.add(neigh)
                if neigh == dest:
                    found = True
        dist += 1
        if found:
            return dist, next_wave
        queue.extend(next_wave)


distance1, wave1 = manhattan_distance_with_wave('1', '2026')
distance2, wave2 = manhattan_distance_with_wave('2', '2026')
distance3, wave3 = manhattan_distance_with_wave('3', '2026')

'''
----------------------- Math proof -----------------------
Based on calculated distance values we need to find a point that is:
29 units from point (47,30)
18 units from point (29,59)
33 units from point (56,35)

Graph distance equals Manhattan distance, so the target (x,y) must satisfy equations:
29 = |x - 47| + |y - 30|
18 = |x - 29| + |y - 59|
33 = |x - 56| + |y - 35|

Use the identity |p| + |q| = max(|p + q|, |p - q|).
Let u = x + y and v = x - y. Setting p = x - a and q = y - b gives
|x - a| + |y - b| = max(|u - (a + b)|, |v - (a - b)|).

The first equation implies |v - 17| <= 29, so v >= -12.
The second implies |v + 30| <= 18, so v <= -12.
Therefore v = -12, which gives y = x + 12.

At v = -12, the v terms equal the three distances (29, 18, 33).
For the u terms not to exceed those distances, all equations require:
u in [48, 106], u in [70, 106], and u in [58, 124].
Their intersection is u in [70, 106].
From 70 <= u <= 106 and u = 2x + 12, we get 29 <= x <= 47.

Therefore x is an integer in [29, 47], and y = x + 12.
'''

solutions_x = list(range(29, 48))

waves_intersection = [el for el in wave1 if el in wave2 and el in wave3]
index_in_wave = waves_intersection.index('2026')

x = solutions_x[index_in_wave]
y = x + 12

print(f'{x},{y}')