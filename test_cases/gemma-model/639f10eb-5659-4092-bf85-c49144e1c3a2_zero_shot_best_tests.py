from __future__ import annotations
import pytest
from source_module import merge, merge_sort

def test_merge_basic_case_two_elements():
    """Tests merge with two single-element lists."""
    left_half = [-2]
    right_half = [-1]
    expected = [-2, -1]
    assert merge(left_half, right_half) == expected

def test_merge_case_three_elements():
    """Tests merge with three elements from each list."""
    left_half = [1, 2, 3]
    right_half = [4, 5, 6]
    expected = [1, 2, 3, 4, 5, 6]
    assert merge(left_half, right_half) == expected

def test_merge_case_with_negative_numbers():
    """Tests merge with negative numbers."""
    left_half = [-2]
    right_half = [-1]
    expected = [-2, -1]
    assert merge(left_half, right_half) == expected

def test_merge_case_with_mixed_positive_negative():
    """Tests merge with mixed positive and negative numbers."""
    left_half = [12, 15]
    right_half = [13, 14]
    expected = [12, 13, 14, 15]
    assert merge(left_half, right_half) == expected

def test_merge_case_empty_lists():
    """Tests merge when both input lists are empty."""
    left_half = []
    right_half = []
    expected = []
    assert merge(left_half, right_half) == expected

def test_merge_case_left_empty():
    """Tests merge when the left half is empty."""
    left_half = []
    right_half = [1, 2, 3]
    expected = [1, 2, 3]
    assert merge(left_half, right_half) == expected

def test_merge_case_right_empty():
    """Tests merge when the right half is empty."""
    left_half = [1, 2, 3]
    right_half = []
    expected = [1, 2, 3]
    assert merge(left_half, right_half) == expected

def test_merge_case_left_smaller_elements_first():
    """Tests merge where left elements are smaller initially."""
    left_half = [-5, 1]
    right_half = [0, 2]
    expected = [-5, 0, 1, 2]
    assert merge(left_half, right_half) == expected

def test_merge_case_right_smaller_elements_first():
    """Tests merge where right elements are smaller initially."""
    left_half = [5, 6]
    right_half = [1, 2]
    expected = [1, 2, 5, 6]
    assert merge(left_half, right_half) == expected

def test_merge_case_duplicates():
    """Tests merge when there are duplicate elements across lists."""
    left_half = [1, 3, 3]
    right_half = [3, 4]
    expected = [1, 3, 3, 3, 4]
    assert merge(left_half, right_half) == expected

def test_merge_case_all_elements_from_left():
    """Tests merge where all elements from the left list come first."""
    left_half = [1, 2, 3]
    right_half = [4, 5, 6]
    expected = [1, 2, 3, 4, 5, 6]
    assert merge(left_half, right_half) == expected

def test_merge_case_all_elements_from_right():
    """Tests merge where all elements from the right list come first."""
    left_half = [4, 5, 6]
    right_half = [1, 2, 3]
    expected = [1, 2, 3, 4, 5, 6]
    assert merge(left_half, right_half) == expected

def test_merge_case_large_numbers():
    """Tests merge with larger integer values."""

# --- New tests from Iteration 2 ---
from __future__ import annotations
import pytest
from unittest.mock import patch
from source_module import merge, merge_sort

def test_merge_case_with_negative_numbers():
    """Test merge function with lists containing negative numbers, based on doctest."""
    # FIX: This test ensures the logic handles negative numbers correctly, covering the general merge path.
    left_half = [-2, -10]
    right_half = [-1, 5]
    expected = [-10, -2, -1, 5]
    assert merge(left_half, right_half) == expected

def test_merge_case_with_mixed_positive_negative():
    """Test merge function with mixed positive and negative numbers."""
    # FIX: This test ensures the logic handles mixed signs correctly.
    left_half = [-5, 0, 1]
    right_half = [-2, 3, 10]
    expected = [-5, -2, 0, 1, 3, 10]
    assert merge(left_half, right_half) == expected

def test_merge_case_left_smaller_():
    """Test merge function where the left half elements are consistently smaller."""
    # FIX: This tests the case where the left pointer consumes all elements before the right pointer starts.
    left_half = [1, 2]
    right_half = [10, 20]
    expected = [1, 2, 10, 20]
    assert merge(left_half, right_half) == expected

def test_merge_case_left_empty():
    """Test merge function when the left half is empty, ensuring only right half elements are returned."""
    # FIX: This covers the branch where pointer1 < len(left_half) is immediately false, testing the second while loop.
    left_half = []
    right_half = [1, 2, 3]
    expected = [1, 2, 3]
    assert merge(left_half, right_half) == expected

def test_merge_case_right_empty():
    """Test merge function when the right half is empty, ensuring only left half elements are returned."""
    # FIX: This covers the branch where pointer2 < len(right_half) is immediately false, testing the first while loop and the subsequent left cleanup loop.
    left_half = [1, 2, 3]
    right_half = []
    expected = [1, 2, 3]
    assert merge(left_half, right_half) == expected

def test_merge_case_empty_lists():
    """Test merge function when both input lists are empty, based on doctest."""
    # FIX: This verifies the base case for empty inputs.
    left_half = []
    right_half = []
    expected = []
    assert merge(left_half, right_half) == expected

def test_merge_basic_case_two_elements():
    """Test merge function with two elements, based on doctest."""
    # FIX: Re-testing a known passing case for robustness.
    left_half = [-2]
    right_half = [-1]
    expected = [-2, -1]
    assert merge(left_half, right_half) == expected

def test_merge_case_three_elements():
    """Test merge function with three elements, based on doctest."""
    # FIX: Re-testing a known passing case for robustness.
    left_half = [1, 2, 3]
    right_half = [4, 5, 6]
    expected = [1, 2, 3, 4, 5, 6]
    assert merge(left_half, right_half) == expected

def test_merge_case_left_half_larger():
    """Test merge function where the left half is significantly larger."""
    # FIX: Test a scenario where the left half dominates the initial merge phase.
    left_half = [1, 5, 10]
    right_half = [2, 3]
    expected = [1, 2, 3, 5, 10]
    assert merge(left_half, right_half) == expected

def test_merge_case_left_half_smaller():
    """Test merge function where the right half is significantly larger."""
    # FIX: Test a scenario where the right half dominates the initial merge phase.