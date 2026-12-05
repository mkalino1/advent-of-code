from collections.abc import Callable
from functools import reduce
from common import input_as_string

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
decision_stack = []
unique_numbers = set()

def explore_display_states():
    unique_numbers.add(reduce(lambda current, button: button(current), decision_stack, 0))
    if len(decision_stack) == 3:
        return
    for button in buttons:
        decision_stack.append(button)
        explore_display_states()
        decision_stack.pop()

explore_display_states()

print(sum(unique_numbers))