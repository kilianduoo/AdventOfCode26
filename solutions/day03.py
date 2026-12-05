
from utils.input_reader import read_grid


# Advent of Code day number
DAY = 3


def part1(grid: list[list[str]]) -> int:
    """Count all squares with trees at their four corners."""
    count = 0

    height = len(grid)
    width = len(grid[0])

    # Loop through every position
    for y in range(height):
        for x in range(width):

            # Skip positions without a tree
            if grid[y][x] != "#":
                continue

            # Calculate the maximum possible square size
            max_size = min(height - y, width - x)

            # Check all possible square sizes
            for size in range(1, max_size):

                # Check the remaining three corners
                if (
                    grid[y][x + size] == "#"
                    and grid[y + size][x] == "#"
                    and grid[y + size][x + size] == "#"
                ):
                    count += 1

    return count



def part2(grid: list[list[str]]) -> int:
    """Count all squares, including rotated squares."""
    trees = set()
    count = 0

    # Store the coordinates of all trees
    for y in range(len(grid)):
        for x in range(len(grid[y])):
            if grid[y][x] == "#":
                trees.add((x, y))

    # Check every pair of trees
    for x1, y1 in trees:
        for x2, y2 in trees:

            # Skip identical points
            if (x1, y1) == (x2, y2):
                continue

            # Calculate the difference between both points
            dx = x2 - x1
            dy = y2 - y1

            # Rotate the vector by 90 degrees
            x3 = x2 - dy
            y3 = y2 + dx

            x4 = x1 - dy
            y4 = y1 + dx

            # Check if both remaining corners contain trees
            if (x3, y3) in trees and (x4, y4) in trees:
                count += 1

    # Each square is counted four times
    return count // 4


def main():
    """Load the input and run both parts of the challenge."""
    data = read_grid(DAY)

    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")


if __name__ == "__main__":
    main()
