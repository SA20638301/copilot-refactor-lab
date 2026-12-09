from main import bubble_sort, sum_of_squares


def test_bubble_sort_unsorted_numbers():
    """Verify that bubble_sort orders unsorted numbers."""
    assert bubble_sort([3, 1, 4, 2]) == [1, 2, 3, 4]


def test_bubble_sort_empty_list():
    """Verify that bubble_sort handles an empty list."""
    assert bubble_sort([]) == []


def test_bubble_sort_already_sorted():
    """Verify that bubble_sort handles an already sorted list."""
    assert bubble_sort([1, 2, 3]) == [1, 2, 3]


def test_bubble_sort_does_not_mutate_input():
    """Verify that bubble_sort leaves the input iterable unchanged."""
    numbers = [4, 2, 3, 1]

    assert bubble_sort(numbers) == [1, 2, 3, 4]
    assert numbers == [4, 2, 3, 1]


def test_sum_of_squares_positive_numbers():
    """Verify the sum of squares for positive numbers."""
    assert sum_of_squares([1, 2, 3]) == 14


def test_sum_of_squares_mixed_numbers():
    """Verify the sum of squares for mixed-sign numbers."""
    assert sum_of_squares([-2, 0, 3]) == 13


def test_sum_of_squares_empty_iterable():
    """Verify that an empty iterable produces zero."""
    assert sum_of_squares([]) == 0
