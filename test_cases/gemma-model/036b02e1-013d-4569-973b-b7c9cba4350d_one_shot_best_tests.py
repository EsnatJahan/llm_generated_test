import pytest
from source_module import find_median_sorted_arrays

def test_find_median_sorted_arrays_odd_total_length():
    """Test case where the combined length is odd, expecting the middle element."""
    # Example: [1, 3] + [2] -> sorted [1, 2, 3]. Median is 2.0
    result = find_median_sorted_arrays([1, 3], [2])
    assert result == 2.0

    # Test case: [1, 2, 3] + [4] -> sorted [1, 2, 3, 4]. Wait, this is even.
    # Test case: [1, 2, 3] + [] -> sorted [1, 2, 3]. Median is 2.0
    result_odd = find_median_sorted_arrays([1, 2, 3], [])
    assert result_odd == 2.0

def test_find_median_sorted_arrays_even_total_length():
    """Test case where the combined length is even, expecting the average of the two middle elements."""
    # Example: [1, 2] + [3, 4] -> sorted [1, 2, 3, 4]. Middle elements 2 and 3. Median is (2+3)/2 = 2.5
    result = find_median_sorted_arrays([1, 2], [3, 4])
    assert result == 2.5

    # Test case: [0, 0] + [0, 0] -> sorted [0, 0, 0, 0]. Middle elements 0 and 0. Median is 0.0
    result_zero = find_median_sorted_arrays([0, 0], [0, 0])
    assert result_zero == 0.0

def test_find_median_sorted_arrays_empty_arrays_raises_value_error():
    """Test that ValueError is raised when both input arrays are empty."""
    with pytest.raises(ValueError, match="Both input arrays are empty."):
        find_median_sorted_arrays([], [])

def test_find_median_sorted_arrays_one_empty_array():
    """Test case where one array is empty, expecting the median of the non-empty array."""
    # Example: [] + [1] -> sorted [1]. Median is 1.0
    result1 = find_median_sorted_arrays([], [1])
    assert result1 == 1.0

    # Test case: [5] + [] -> sorted [5]. Median is 5.0
    result2 = find_median_sorted_arrays([5], [])
    assert result2 == 5.0

def test_find_median_sorted_arrays_negative_numbers():
    """Test case involving negative numbers."""
    # Example: [-1000] + [1000] -> sorted [-1000, 1000]. Middle elements -1000 and 1000. Median is (-1000 + 1000) / 2 = 0.0
    result = find_median_sorted_arrays([-1000], [1000])
    assert result == 0.0

    # Example: [-1.1, -2.2] + [-3.3, -4.4] -> sorted [-4.4, -3.3, -2.2, -1.1]. Middle elements -3.3 and -2.2. Median is (-3.3 + -2.2) / 2 = -5.5 / 2 = -2.75
    result_neg = find_median_sorted_arrays([-1.1, -2.2], [-3.3, -4.4])
    assert result_neg == -2.75

def test_find_median_sorted_arrays_mixed_positive_and_negative():
    """Test case with mixed positive and negative numbers."""
    # Test case: [-5, 0] + [1, 2] -> sorted [-5, 0, 1, 2]. Middle elements 0 and 1. Median is (0+1)/2 = 0.5
    result = find_median_sorted_arrays([-5, 0], [1, 2])
    assert result == 0.5