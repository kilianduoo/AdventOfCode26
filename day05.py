
from utils.input_reader import read_text


# Advent of Code day number
DAY = 5


def press_button(value: int, button: str) -> int:
    """Apply a button operation to the current value."""

    # Remove the square brackets
    button = button[1:-1]

    # Convert to octal digits
    if button == "oct":
        return int(oct(value)[2:])

    # Remove the last digit
    elif button == "bksp":
        return value // 10

    # Multiply the value
    elif button.startswith("*"):
        return value * int(button[1:])

    # Divide the value
    elif button.startswith("/"):
        return value // int(button[1:])

    # Replace digits
    elif "->" in button:
        old, new = button.split("->")
        return int(str(value).replace(old, new))

    # Append a number
    else:
        return int(str(value) + button)


def part1(buttons: list[str]) -> int:
    """Find the sum of all reachable numbers."""

    numbers = {0}

    # Allow up to three button presses
    for _ in range(3):
        new_numbers = set()

        # Try all possible button operations
        for number in numbers:
            for button in buttons:
                new_numbers.add(press_button(number, button))

        # Store all unique reachable numbers
        numbers.update(new_numbers)

    return sum(numbers)



def part2(buttons: list[str]) -> int:
    """Find the sum of all reachable four-digit numbers."""

    numbers = {0}
    current_numbers = {0}

    # Continue until no new numbers are found
    while current_numbers:
        new_numbers = set()

        for number in current_numbers:
            for button in buttons:
                result = press_button(number, button)

                # Only store valid and unknown numbers
                if result <= 9999 and result not in numbers:
                    new_numbers.add(result)

        # Store all discovered numbers
        numbers.update(new_numbers)

        # Only process newly discovered numbers next
        current_numbers = new_numbers

    return sum(numbers)



def main():
    """Load the input and run both parts of the challenge."""

    data = read_text(DAY).split()

    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")


if __name__ == "__main__":
    main()
