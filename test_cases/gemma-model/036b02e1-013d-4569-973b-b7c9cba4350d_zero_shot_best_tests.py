import pytest
from source_module import find_median_sorted_arrays

def test_find_median_odd_total_length():
    """
    Tests the case where the combined length is odd, expecting the middle element.
    Based on doctest: find_median_sorted_arrays([1, 3], [2]) == 2.0
    """
    result = find_median_sorted_arrays([1, 3], [2])
    assert result == 2.0

def test_find_median_even_total_length():
    """
    Tests the case where the combined length is even, expecting the average of the two middle elements.
    Based on doctest: find_median_sorted_arrays([1, 2], [3, 4]) == 2.5
    """
    result = find_median_sorted_arrays([1, 2], [3, 4])
    assert result == 2.5

def test_find_median_with_duplicates():
    """
    Tests the case with duplicate numbers.
    Based on doctest: find_median_sorted_arrays([0, 0], [0, 0]) == 0.0
    """
    result = find_median_sorted_arrays([0, 0], [0, 0])
    assert result == 0.0

def test_find_median_with_negative_numbers():
    """
    Tests the case involving negative numbers.
    Based on doctest: find_median_sorted_arrays([-1.1, -2.2], [-3.3, -4.4]) == -2.75
    """
    result = find_median_sorted_arrays([-1.1, -2.2], [-3.3, -4.4])
    assert result == -2.75

def test_find_median_with_large_magnitude_numbers():
    """
    Tests the case with large magnitude numbers that average to zero.
    Based on doctest: find_median_sorted_arrays([-1000], [1000]) == 0.0
    """
    result = find_median_sorted_arrays([-1000], [1000])
    assert result == 0.0

def test_find_median_one_empty_array_first():
    """
    Tests the case where the first array is empty.
    Based on doctest: find_median_sorted_arrays([], [1]) == 1.0
    """
    result = find_median_sorted_arrays([], [1])
    assert result == 1.0

def test_find_median_one_empty_array_second():
    """
    Tests the case where the second array is empty.
    (Symmetric to the previous test, testing the other branch of the empty check)
    """
    result = find_median_sorted_arrays([5], [])
    assert result == 5.0

def test_find_median_both_empty_raises_value_error():
    """
    Tests the edge case where both input arrays are empty, expecting a ValueError.
    Based on doctest: find_median_sorted_arrays([], []) raises ValueError.
    """
    with pytest.raises(ValueError, match="Both input arrays are empty."):
        find_median_sorted_arrays([], [])