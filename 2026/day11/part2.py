from common import input_as_lines

lines = input_as_lines(__file__)

instructions = []
for line in lines:
    inversed_expression, condition, *_ = line.split(" = ")[1].split(" if ") + [None]
    if inversed_expression.startswith("acc"):
        inversed_expression = inversed_expression.replace("+", "-")
    condition_operand = condition[4] if condition else None
    condition_val = int(condition[6:]) if condition else None
    instructions.append((inversed_expression, condition_val, condition_operand))

def merge_ranges():
    ranges.sort()
    i = 0
    while i < len(ranges) - 1:
        start1, end1 = ranges[i]
        start2, end2 = ranges[i + 1]
        if end1 >= start2 - 1:
            ranges[i] = (min(start1, start2), max(end1, end2))
            del ranges[i + 1]
        else:
            i += 1

ranges = [(2026, 2026)]

# Work backwards from the target, tracking values that can reach it
for inversed_expression, condition_val, operand in reversed(instructions):
    new_ranges = []

    for range_start, range_end in ranges:
        # Apply the inverse expression to each endpoint of the range from previous
        acc = range_start
        new_range_start = eval(inversed_expression)
        acc = range_end
        new_range_end = eval(inversed_expression)

        # The inverse may reverse endpoint order; keep the range ascending
        new_range_start, new_range_end = min(new_range_start, new_range_end), max(new_range_start, new_range_end)

        # An unconditional instruction simply pass the new range to next iteration
        if condition_val is None:
            new_ranges.append((new_range_start, new_range_end))
            continue

        # Check each ranges endpoints to determine which portions belong to each branch
        is_range_start = eval(f"{range_start} {operand} {condition_val}")
        is_range_end = eval(f"{range_end} {operand} {condition_val}")
        is_new_range_start = eval(f"{new_range_start} {operand} {condition_val}")
        is_new_range_end = eval(f"{new_range_end} {operand} {condition_val}")

        # Inputs that fail the condition take the unchanged branch
        if not is_range_start and is_range_end:
            new_ranges.append((range_start, condition_val))
        elif is_range_start and not is_range_end:
            new_ranges.append((condition_val, range_end))
        elif not is_range_start and not is_range_end:
            new_ranges.append((range_start, range_end))

        # Inputs that satisfy the condition take the inverse-transformed branch
        if is_new_range_start and not is_new_range_end:
            new_ranges.append((new_range_start, condition_val - 1))
        elif not is_new_range_start and is_new_range_end:
            new_ranges.append((condition_val + 1, new_range_end))
        elif is_new_range_start and is_new_range_end:
            new_ranges.append((new_range_start, new_range_end))

    ranges = new_ranges
    merge_ranges()

print(sum([end - start + 1 for start, end in ranges]))