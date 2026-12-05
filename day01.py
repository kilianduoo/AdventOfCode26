
from collections import Counter
from math import prod

from utils.input_reader import read_numbers


# Advent of Code day number
DAY = 1


def part1(ids: list[int]) -> int:
    """Calculate the product of the three most frequent IDs."""

    # Count how often each ID appears
    counts = Counter(ids)

    # Find the three most frequent IDs and multiply them
    return prod(number for number, count in counts.most_common(3))


def part2(ids: list[int]) -> int:
    """Calculate the product of the three least frequent IDs."""

    # Count how often each ID appears
    counts = Counter(ids)

    # Sort IDs by frequency and multiply the first three
    return prod(sorted(counts, key=counts.get)[:3])


def main():
    """Load the input and run both parts of the challenge."""

    # Read the input file for the current day
    data = read_numbers(DAY)

    # Print the results of both parts
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")


# Only run main when this file is executed directly
if __name__ == "__main__":
    main()
