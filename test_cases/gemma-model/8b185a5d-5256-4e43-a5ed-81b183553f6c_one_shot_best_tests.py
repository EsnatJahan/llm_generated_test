import pytest
from source_module import find_min

def test_find_min_example_one():
    """Tests the known correct value for [1, 2, 3, 4, 5] which is 1."""
    assert find_min([1, 2, 3, 4, 5]) == 1

def test_find_min_example_two():
    """Tests the known correct value for [5, 5, 5, 5, 5] which is 5."""
    assert find_min([5, 5, 5, 5, 5]) == 5

def test_find_min_example_three():
    """Tests the known correct value for [5, 5, 5, 5] which is 0."""
    assert find_min([5, 5, 5, 5]) == 0

def test_find_min_single_element():
    """Tests the case with a single element [3] which should return the element itself."""
    assert find_min([3]) == 3

def test_find_min_empty_list():
    """Tests the edge case of an empty list, which should return 0."""
    assert find_min([]) == 0

def test_find_min_all_zeros():
    """Tests the case where all elements are zero."""
    assert find_min([0, 0, 0, 0]) == 0

def test_find_min_mixed_positive_and_negative():
    """Tests a case with mixed positive and negative numbers [-1, -5, 5, 1] which should return 0."""
    assert find_min([-1, -5, 5, 1]) == 0

def test_find_min_large_repeated_value():
    """Tests a case with many identical large numbers [9, 9, 9, 9, 9] which should return 9."""
    assert find_min([9, 9, 9, 9, 9]) == 9

def test_find_min_mixed_values_one():
    """Tests a case [1, 5, 10, 3] which should result in a difference of 1."""
    assert find_min([1, 5, 10, 3]) == 1

def test_find_min_mixed_values_zero():
    """Tests a case [-1, 0, 1] which should result in a difference of 0."""
    assert find_min([-1, 0, 1]) == 0

def test_find_min_descending_range():
    """Tests the case using range(10, 0, -1) which should return 1."""
    # range(10, 0, -1) is [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]
    assert find_min(list(range(10, 0, -1))) == 1