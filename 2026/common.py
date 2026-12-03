from pathlib import Path

def input_as_string(file_path: str) -> str:
    input_path = Path(file_path).resolve().parent / "input.txt"
    return input_path.read_text(encoding="utf-8")

def input_as_ints(file_path: str) -> list[int]:
    lines = input_as_string(file_path).splitlines()
    return [int(line) for line in lines]
