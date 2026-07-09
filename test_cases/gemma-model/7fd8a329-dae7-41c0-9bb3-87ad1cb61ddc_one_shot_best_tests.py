import pytest
from source_module import average_absolute_deviation

def test_average_absolute_deviation_single_element_zero():
    """Test case for a list containing a single zero, expected result is 0.0."""
    assert average_absolute_deviation([0]) == 0.0

def test_average_absolute_deviation_simple_set():
    """Test case for a simple set of numbers [4, 1, 3, 2], expected result is 1.0."""
    assert average_absolute_deviation([4, 1, 3, 2]) == 1.0

def test_average_absolute_deviation_larger_set():
    """Test case for a larger set of numbers [2, 70, 6, 50, 20, 8, 4, 0], expected result is 20.0."""
    assert average_absolute_deviation([2, 70, 6, 50, 20, 8, 4, 0]) == 20.0

def test_average_absolute_deviation_negative_and_mixed():
    """Test case for a list with negative numbers and zero [-20, 0, 30, 15], expected result is 16.25."""
    assert average_absolute_deviation([-20, 0, 30, 15]) == 16.25

def test_average_absolute_deviation_empty_list_raises_value_error():
    """Test that an empty list raises a ValueError as specified in the docstring."""
    with pytest.raises(ValueError, match="List is empty"):
        average_absolute_deviation([])

def test_average_absolute_deviation_list_with_negatives_and_zero():
    """Test case for a list containing negatives and zero, ensuring correct calculation."""
    # Test case: [-1, 1] -> Avg = 0. AD = (| -1 - 0 | + | 1 - 0 |) / 2 = 2 / 2 = 1.0
    assert average_absolute_deviation([-1, 1]) == 1.0

def test_average_absolute_deviation_all_same_numbers():
    """Test case where all numbers are the same (e.g., [5, 5, 5]), expected result is 0.0."""
    assert average_absolute_deviation([5, 5, 5]) == 0.0

def test_average_absolute_deviation_list_with_negative_average():
    """Test case where the average is negative, ensuring absolute deviations are calculated correctly."""
    # Test case: [-10, -20] -> Avg = -15. AD = (| -10 - (-15) | + | -20 - (-15) |) / 2 = (5 + 5) / 2 = 5.0
    assert average_absolute_deviation([-10, -20]) == 5.0