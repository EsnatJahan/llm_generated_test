import pytest
from source_module import is_monotonic

def test_is_monotonic_strictly_increasing():
    """Test case for a strictly increasing list."""
    assert is_monotonic([1, 2, 3, 4]) is True

def test_is_monotonic_non_decreasing():
    """Test case for a non-decreasing list (allows duplicates)."""
    assert is_monotonic([1, 2, 2, 3]) is True

def test_is_monotonic_strictly_decreasing():
    """Test case for a strictly decreasing list."""
    assert is_monotonic([5, 4, 3, 2]) is True

def test_is_monotonic_non_increasing():
    """Test case for a non-increasing list (allows duplicates)."""
    assert is_monotonic([6, 5, 4, 4]) is True

def test_is_monotonic_not_monotonic_increasing_then_decreasing():
    """Test case for a list that increases then decreases (not monotonic)."""
    assert is_monotonic([1, 3, 2]) is False

def test_is_monotonic_not_monotonic_increasing_then_decreasing_long():
    """Test case for a longer list that increases then decreases (not monotonic)."""
    assert is_monotonic([1, 2, 3, 4, 5, 6, 5]) is False

def test_is_monotonic_all_equal():
    """Test case for a list where all elements are equal."""
    assert is_monotonic([0, 0, 0]) is True

def test_is_monotonic_all_negative_decreasing():
    """Test case for a list of negative numbers in decreasing order."""
    assert is_monotonic([-5, -6, -7]) is True

def test_is_monotonic_all_negative_increasing():
    """Test case for a list of negative numbers in increasing order."""
    assert is_monotonic([-7, -6, -5]) is True

def test_is_monotonic_mixed_signs_monotonic():
    """Test case for a list that is monotonic across zero."""
    assert is_monotonic([-100, 0, 100]) is True

def test_is_monotonic_mixed_signs_not_monotonic():
    """Test case for a list with mixed signs that is not monotonic."""
    assert is_monotonic([-1, 1, -1]) is False

def test_is_monotonic_single_element():
    """Test case for a list with a single element (always monotonic)."""
    assert is_monotonic([42]) is True

def test_is_monotonic_two_elements_increasing():
    """Test case for two elements in increasing order."""
    assert is_monotonic([1, 5]) is True

def test_is_monotonic_two_elements_decreasing():
    """Test case for two elements in decreasing order."""
    assert is_monotonic([5, 1]) is True

def test_is_monotonic_two_elements_decreasing_boundary():
    """Test case for two elements where the first is greater than the second."""
    assert is_monotonic([10, 5]) is True

def test_is_monotonic_two_elements_increasing_boundary():
    """Test case for two elements where the first is less than the second."""
    assert is_monotonic([5, 10]) is True