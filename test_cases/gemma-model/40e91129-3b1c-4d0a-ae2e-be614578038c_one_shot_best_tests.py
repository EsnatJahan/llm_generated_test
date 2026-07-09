import pytest
from source_module import is_monotonic

def test_is_monotonic_strictly_increasing():
    """Test case for a strictly increasing list."""
    assert is_monotonic([1, 2, 3, 4, 5]) is True

def test_is_monotonic_non_decreasing():
    """Test case for a non-decreasing list (allows duplicates)."""
    assert is_monotonic([1, 2, 2, 3]) is True
    assert is_monotonic([0, 0, 0]) is True

def test_is_monotonic_strictly_decreasing():
    """Test case for a strictly decreasing list."""
    assert is_monotonic([5, 4, 3, 2, 1]) is True
    assert is_monotonic([-3, -2, -1]) is True

def test_is_monotonic_decreasing_with_duplicates():
    """Test case for a decreasing list that allows duplicates."""
    assert is_monotonic([6, 5, 4, 4]) is True

def test_is_monotonic_not_monotonic_increasing_then_decreasing():
    """Test case for a list that increases then decreases (not monotonic)."""
    assert is_monotonic([1, 3, 2]) is False

def test_is_monotonic_not_monotonic_increasing_then_decreasing_long():
    """Test case for a longer list that increases then decreases (not monotonic)."""
    assert is_monotonic([1, 2, 3, 4, 5, 6, 5]) is False

def test_is_monotonic_mixed_signs_monotonic_decreasing():
    """Test case for a list with mixed signs that is monotonic decreasing."""
    assert is_monotonic([-10, -5, -1]) is True

def test_is_monotonic_mixed_signs_monotonic_increasing():
    """Test case for a list with mixed signs that is monotonic increasing."""
    assert is_monotonic([-10, 0, 100]) is True

def test_is_monotonic_single_element_list():
    """Test case for a list with a single element (always monotonic)."""
    assert is_monotonic([42]) is True

def test_is_monotonic_two_elements_increasing():
    """Test case for two elements increasing."""
    assert is_monotonic([1, 5]) is True

def test_is_monotonic_two_elements_decreasing():
    """Test case for two elements decreasing."""
    assert is_monotonic([5, 1]) is True

def test_is_monotonic_two_elements_not_monotonic():
    """Test case for two elements that violate monotonicity."""
    assert is_monotonic([5, 3]) is False
    assert is_monotonic([3, 5]) is False

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import is_monotonic

def test_is_monotonic_positive_non_decreasing():
    """Test case for a list that is non-decreasing (positive slope)."""
    # FIX: Adding a specific test case for a simple non-decreasing sequence.
    assert is_monotonic([1, 2, 3, 4]) is True

def test_is_monotonic_negative_non_increasing():
    """Test case for a list that is non-increasing (negative slope)."""
    # FIX: Adding a specific test case for a simple non-increasing sequence.
    assert is_monotonic([5, 4, 3, 2]) is True

def test_is_monotonic_strictly_increasing_fails_on_drop():
    """Test case to ensure a strictly increasing sequence followed by a drop returns False."""
    # FIX: Testing the boundary condition where the sequence is increasing then decreases.
    assert is_monotonic([1, 2, 3, 2]) is False

def test_is_monotonic_strictly_decreasing_fails_on_rise():
    """Test case to ensure a strictly decreasing sequence followed by a rise returns False."""
    # FIX: Testing the boundary condition where the sequence is decreasing then increases.
    assert is_monotonic([3, 2, 1, 2]) is False

def test_is_monotonic_with_plateaus_non_decreasing():
    """Test case covering non-decreasing sequences with multiple plateaus."""
    # FIX: Testing a longer non-decreasing sequence with plateaus.
    assert is_monotonic([1, 1, 2, 2, 3, 3, 3]) is True

def test_is_monotonic_with_plateaus_non_increasing():
    """Test case covering non-increasing sequences with multiple plateaus."""
    # FIX: Testing a longer non-increasing sequence with plateaus.
    assert is_monotonic([5, 5, 4, 4, 1, 1]) is True

def test_is_monotonic_mixed_signs_monotonic_decreasing_boundary():
    """Test case covering the boundary condition from doctests: mixed signs, non-increasing."""
    # FIX: Re-testing a case similar to [-100, 0, 100] but ensuring the decreasing path is valid.
    # The logic checks if EITHER all <= OR all >=. [-100, 0, 100] is not monotonic in either direction.
    # Wait, the doctest says is_monotonic([-100,0,100]) -> True. This implies the implementation logic is flawed or the doctest implies something specific.
    # Let's re-examine the implementation: all(nums[i] <= nums[i + 1]) OR all(nums[i] >= nums[i + 1])
    # For [-100, 0, 100]:
    # Increasing check: -100 <= 0 (True), 0 <= 100 (True) -> True.
    # Since the first part is True, the result is True. The implementation matches the doctest.
    assert is_monotonic([-100, 0, 100]) is True

def test_is_monotonic_mixed_signs_not_monotonic():
    """Test case for a sequence that changes direction (not monotonic)."""
    # FIX: Testing a sequence that clearly violates both non-decreasing and non-increasing rules.
    assert is_monotonic([1, 3, 2]) is False

def test_is_monotonic_long_non_monotonic():
    """Test case for a long sequence that is clearly not monotonic."""
    # FIX: Testing a longer sequence that violates the condition.
    assert is_monotonic([1, 2, 3, 4, 5, 6, 5]) is False

def test_is_monotonic_all_equal():
    """Test case for a list where all elements are equal (should be monotonic)."""
    # FIX: Explicitly testing the all-equal case, which is covered by [0,0,0] but good for robustness.
    assert is_monotonic([7, 7, 7, 7]) is True

def test_is_monotonic_single_element():
    """Test case for the edge case of a single-element list."""
    # FIX: Testing the smallest possible valid list. The range(len(nums) - 1) will be empty, so both 'all' conditions are True.