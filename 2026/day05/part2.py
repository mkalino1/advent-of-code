from collections.abc import Callable
from sys import setrecursionlimit
from common import input_as_string

# Default Python recursion limit is too low to reach every display state
setrecursionlimit(5000)

button_texts = input_as_string(__file__).split(' ')

def button_factory(text: str) -> Callable[[int], int]:
    if 'bksp' in text:
        return lambda value: int(value / 10)
    if 'oct' in text:
        return lambda value: int(oct(value)[2:])
    if '->' in text:
        return lambda value: int(str(value).replace(text[1], text[-2]))
    if '/' in text:
        return lambda value: int(value / int(text[2]))
    if '*' in text:
        return lambda value: value * int(text[2])
    return lambda value: int(str(value) + text[1])

buttons = [button_factory(text) for text in button_texts]
unique_numbers = set()

def explore_display_states(display_value):
    if display_value > 9999 or display_value in unique_numbers:
        return
    unique_numbers.add(display_value)
    for button in buttons:
        explore_display_states(button(display_value))

explore_display_states(0)

print(sum(unique_numbers))