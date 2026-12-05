
from pathlib import Path


# Path to the folder containing all input files
INPUT_DIR = Path(__file__).resolve().parents[1] / "inputs"


def read_text(day: int) -> str:
    """Read the entire input file as a string."""
    path = INPUT_DIR / f"day{day:02d}.txt"
    return path.read_text(encoding="utf-8")


def read_lines(day: int) -> list[str]:
    """Read the input file as a list of lines."""
    return read_text(day).splitlines()


def read_numbers(day: int) -> list[int]:
    """Read each line and convert it to an integer."""
    return [int(line) for line in read_lines(day)]


def read_grid(day: int) -> list[list[str]]:
    """Read the input as a two-dimensional character grid."""
    return [list(line) for line in read_lines(day)]
