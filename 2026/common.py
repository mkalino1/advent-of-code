from pathlib import Path

def input_as_string(file_path: str) -> str:
    input_path = Path(file_path).resolve().parent / "input.txt"
    return input_path.read_text(encoding="utf-8")

def input_as_lines(file_path: str) -> list[str]:
    return input_as_string(file_path).splitlines()

def input_as_ints(file_path: str) -> list[int]:
    return [int(line) for line in input_as_lines(file_path)]

def input_as_regions(file_path: str) -> list[list[str]]:
    return [region.splitlines() for region in input_as_string(file_path).split('\n\n')]
