"""Utility functions for sorting numbers and summing squared values."""


# This function has been refactored to stop early when no swaps are needed.
def bubble_sort(numbers):
    """Sort an iterable of comparable values using bubble sort.

    Args:
        numbers: An iterable containing comparable values.

    Returns:
        A new list containing the values in ascending order.
    """
    sorted_numbers = list(numbers)

    for end in range(len(sorted_numbers) - 1, 0, -1):
        swapped = False

        for index in range(end):
            if sorted_numbers[index] > sorted_numbers[index + 1]:
                sorted_numbers[index], sorted_numbers[index + 1] = (
                    sorted_numbers[index + 1],
                    sorted_numbers[index],
                )
                swapped = True

        if not swapped:
            break

    return sorted_numbers


# This function has been simplified.
def sum_of_squares(numbers):
    """Return the sum of the squares of values in an iterable.

    Args:
        numbers: An iterable containing numeric values.

    Returns:
        The sum of each value multiplied by itself.
    """
    return sum(number * number for number in numbers)
