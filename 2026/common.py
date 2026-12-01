from pathlib import Path

def input_as_ints(file_path: str) -> list[int]:
    input_path = Path(file_path).resolve().parent / "input.txt"
    lines = input_path.read_text(encoding="utf-8").splitlines()
    return [int(line) for line in lines]
