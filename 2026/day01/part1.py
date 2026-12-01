from collections import Counter
from math import prod
from common import input_as_ints

lines = input_as_ints(__file__)

most_common = Counter(lines).most_common(3)

print(prod([value for value, _ in most_common]))
