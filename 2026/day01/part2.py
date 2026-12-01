from collections import Counter
from math import prod
from common import input_as_ints

lines = input_as_ints(__file__)

least_common = Counter(lines).most_common()[::-1][:3]

print(prod([value for value, _ in least_common]))