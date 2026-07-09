from __future__ import annotations
import pytest
from source_module import mean

def test_mean_standard_case_one() -> None:
    """Test mean calculation for a standard list of numbers."""
    # Based on doctest: mean([3, 6, 9, 12, 15, 18, 21]) == 12.0
    result = mean([3, 6, 9, 12, 15, 18, 21])
    assert result == 12.0

def test_mean_standard_case_two() -> None:
    """Test mean calculation for another standard list of numbers."""
    # Based on doctest: mean([5, 10, 15, 20, 25, 30, 35]) == 20.0
    result = mean([5, 10, 15, 20, 25, 30, 35])
    assert result == 20.0

def test_mean_standard_case_float_result() -> None:
    """Test mean calculation resulting in a float."""
    # Based on doctest: mean([1, 2, 3, 4, 5, 6, 7, 8]) == 4.5
    result = mean([1, 2, 3, 4, 5, 6, 7, 8])
    assert result == 4.5

def test_mean_with_negative_numbers() -> None:
    """Test mean calculation when the list contains negative numbers."""
    # Test case: mean([-1, 1, 3]) = 3 / 3 = 1.0
    result = mean([-1, 1, 3])
    assert result == 1.0

def test_mean_with_zero() -> None:
    """Test mean calculation when the list contains zero."""
    # Test case: mean([0, 0, 0]) = 0.0
    result = mean([0, 0, 0])
    assert result == 0.0

def test_mean_single_element() -> None:
    """Test mean calculation for a list with a single element."""
    # Test case: mean([42]) = 42.0
    result = mean([42])
    assert result == 42.0

def test_mean_empty_list_raises_value_error() -> None:
    """Test that mean raises a ValueError when given an empty list."""
    with pytest.raises(ValueError) as excinfo:
        mean([])
    assert "List is empty" in str(excinfo.value)