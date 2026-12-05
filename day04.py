
from utils.input_reader import read_lines


# Advent of Code day number
DAY = 4


def min_instructions(barcode: str) -> int:
    """Find the shortest repeating color pattern."""

    # Try every possible pattern length
    for size in range(1, len(barcode) + 1):
        pattern = ["?"] * size
        valid = True

        for index, char in enumerate(barcode):

            # Skip unknown colors
            if char == "?":
                continue

            # Find the position in the pattern
            position = index % size

            # Check for conflicting colors
            if pattern[position] != "?" and pattern[position] != char:
                valid = False
                break

            # Store the color
            pattern[position] = char

        if valid:
            return size


def part1(barcodes: list[str]) -> int:
    """Calculate the total number of required instructions."""
    total = 0

    for barcode in barcodes:
        total += min_instructions(barcode)

    return total


def part2(barcodes: list[str]) -> int:
    """Calculate the instructions for one large barcode."""

    # Combine all lines into one barcode
    barcode = "".join(barcodes)

    return min_instructions(barcode)


def main():
    """Load the input and run both parts of the challenge."""
    data = read_lines(DAY)

    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")


if __name__ == "__main__":
    main()
