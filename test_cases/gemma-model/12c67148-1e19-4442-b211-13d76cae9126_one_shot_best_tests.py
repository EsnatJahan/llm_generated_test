from __future__ import annotations
import pytest
from source_module import mean

def test_mean_standard_case_one():
    """Test the mean calculation for a standard list of integers."""
    # Based on doctest: mean([3, 6, 9, 12, 15, 18, 21]) == 12.0
    assert mean([3, 6, 9, 12, 15, 18, 21]) == 12.0

def test_mean_standard_case_two():
    """Test the mean calculation for another standard list of integers."""
    # Based on doctest: mean([5, 10, 15, 20, 25, 30, 35]) == 20.0
    assert mean([5, 10, 15, 20, 25, 30, 35]) == 20.0

def test_mean_standard_case_float_result():
    """Test the mean calculation resulting in a float."""
    # Based on doctest: mean([1, 2, 3, 4, 5, 6, 7, 8]) == 4.5
    assert mean([1, 2, 3, 4, 5, 6, 7, 8]) == 4.5

def test_mean_with_negative_numbers():
    """Test the mean calculation when the list contains negative numbers."""
    # Test case: mean([-1, 1, 3]) = 3 / 3 = 1.0
    assert mean([-1, 1, 3]) == 1.0

def test_mean_with_zero():
    """Test the mean calculation when the list contains zero."""
    # Test case: mean([0, 10, 20]) = 30 / 3 = 10.0
    assert mean([0, 10, 20]) == 10.0

def test_mean_empty_list_raises_value_error():
    """Test that calling mean with an empty list raises a ValueError."""
    with pytest.raises(ValueError) as excinfo:
        mean([])
    assert "List is empty" in str(excinfo.value)