
from collections import Counter
from math import prod

from utils.input_reader import read_numbers, read_text


# Advent of Code day number
DAY = 2

sequence = "roygbv"


def part1(ids: str) -> int:
    distance = 0
    current_position = 0

    for char in ids:
        # Find the position of the next color
        target_position = sequence.index(char)

        # Calculate the distance using modulo
        steps = (target_position - current_position - 1) % 6 + 1

        # Update distance and current position
        distance += steps
        current_position = target_position

    return distance



def part2(ids: str) -> int:
    counts = Counter(ids)
    distance = 0
    current_position = 0

    for _ in range(len(ids)):
        # Check distances from longest to shortest
        for steps in range(6, 0, -1):
            target_position = (current_position + steps) % 6
            char = sequence[target_position]

            # Check if the color is still available
            if counts[char] > 0:
                counts[char] -= 1
                distance += steps
                current_position = target_position
                break

    return distance
    

def main():
    """Load the input and run both parts of the challenge."""

    # Read the input file for the current day
    data = read_text(DAY)

    # Print the results of both parts
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")


# Only run main when this file is executed directly
if __name__ == "__main__":
    main()
