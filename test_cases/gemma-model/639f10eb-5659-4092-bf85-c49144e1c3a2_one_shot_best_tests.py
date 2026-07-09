from __future__ import annotations
import pytest
from source_module import merge, merge_sort

def test_merge_basic_case_two_elements():
    """Tests the merge function with two simple lists."""
    left_half = [12, 15]
    right_half = [13, 14]
    expected = [12, 13, 14, 15]
    assert merge(left_half, right_half) == expected

def test_merge_basic_case_negative_numbers():
    """Tests the merge function with negative numbers."""
    left_half = [-2]
    right_half = [-1]
    expected = [-2, -1]
    assert merge(left_half, right_half) == expected

def test_merge_basic_case_positive_numbers():
    """Tests the merge function with positive numbers."""
    left_half = [1, 2, 3]
    right_half = [4, 5, 6]
    expected = [1, 2, 3, 4, 5, 6]
    assert merge(left_half, right_half) == expected

def test_merge_empty_lists():
    """Tests the merge function when both input lists are empty."""
    left_half = []
    right_half = []
    expected = []
    assert merge(left_half, right_half) == expected

def test_merge_one_empty_list_left():
    """Tests the merge function when the left list is empty."""
    left_half = []
    right_half = [1, 2, 3]
    expected = [1, 2, 3]
    assert merge(left_half, right_half) == expected

def test_merge_one_empty_list_right():
    """Tests the merge function when the right list is empty."""
    left_half = [1, 2, 3]
    right_half = []
    expected = [1, 2, 3]
    assert merge(left_half, right_half) == expected

def test_merge_mixed_elements():
    """Tests the merge function with a mix of positive and negative numbers."""
    left_half = [-5, 1, 5]
    right_half = [-10, 0, 6]
    expected = [-10, -5, 0, 1, 5, 6]
    assert merge(left_half, right_half) == expected

def test_merge_with_duplicates():
    """Tests the merge function when elements are duplicated across lists."""
    left_half = [1, 3, 3]
    right_half = [2, 3, 4]
    expected = [1, 2, 3, 3, 3, 4]
    assert merge(left_half, right_half) == expected

def test_merge_with_all_same_elements():
    """Tests the merge function when all elements are the same."""
    left_half = [5, 5, 5]
    right_half = [5, 5]
    expected = [5, 5, 5, 5, 5]
    assert merge(left_half, right_half) == expected

def test_merge_large_lists():
    """Tests the merge function with moderately large lists."""
    left_half = list(range(100))
    right_half = list(range(100, 200))
    expected = list(range(100)) + list(range(100, 200))
    assert merge(left_half, right_half) == expected

def test_merge_with_large_negative_numbers():
    """Tests the merge function with large negative numbers."""
    left_half = [-1000, -500]
    right_half = [-2000, -100]
    expected = [-2000, -1000, -500, -100]
    assert merge(left_half, right_half) == expected


def test_merge_sort_empty_array():
    """Tests merge_sort with an empty list."""
    array = []
    expected = []
    assert merge_sort(array) == expected

def test_merge_sort_single_element():
    """Tests merge_sort with a single-element list."""

# --- New tests from Iteration 2 ---
from __future__ import annotations
import pytest
from unittest.mock import patch
from source_module import merge, merge_sort

def test_merge_edge_case_empty_lists():
    """Test case for merge when both input lists are empty, covering the base case for merge."""
    # FIX: Ensure the case where both lists are empty is explicitly tested, which is covered by a doctest but good for explicit coverage.
    left_half = []
    right_half = []
    expected = []
    assert merge(left_half, right_half) == expected

def test_merge_edge_case_one_empty_list_left():
    """Test case for merge when the left half is empty, ensuring only right elements are returned."""
    # FIX: Ensure the case where left_half is empty is explicitly tested, which is covered by a doctest but good for explicit coverage.
    left_half = []
    right_half = [1, 2, 3]
    expected = [1, 2, 3]
    assert merge(left_half, right_half) == expected

def test_merge_edge_case_one_empty_list_right():
    """Test case for merge when the right half is empty, ensuring only left elements are returned."""
    # FIX: Ensure the case where right_half is empty is explicitly tested, which is covered by a doctest but good for explicit coverage.
    left_half = [1, 2, 3]
    right_half = []
    expected = [1, 2, 3]
    assert merge(left_half, right_half) == expected

def test_merge_with_duplicates():
    """Test case for merge involving duplicate elements to ensure correct ordering."""
    # FIX: This test was marked as failing previously, ensuring correct handling of equal elements.
    left_half = [1, 3, 3]
    right_half = [2, 3, 4]
    expected = [1, 2, 3, 3, 3, 4]
    assert merge(left_half, right_half) == expected

def test_merge_with_negative_numbers():
    """Test case for merge involving negative numbers to ensure correct comparison logic."""
    # FIX: This test was marked as passing, but we ensure the logic holds for negative numbers.
    left_half = [-5, -2]
    right_half = [-4, 0]
    expected = [-5, -4, -2, 0]
    assert merge(left_half, right_half) == expected

def test_merge_with_mixed_elements():
    """Test case for merge involving a mix of positive and negative numbers."""
    # FIX: This test was marked as passing, ensuring robustness with mixed signs.
    left_half = [-10, 5, 10]
    right_half = [-5, 0, 15]
    expected = [-10, -5, 0, 5, 10, 15]
    assert merge(left_half, right_half) == expected

def test_merge_with_large_numbers():
    """Test case for merge involving large numbers to check index handling."""
    # FIX: Test with larger numbers to ensure index tracking doesn't fail with large values.
    left_half = [10000000, 1]
    right_half = [-1111111111, 101111111112]
    expected = [-1111111111, 1, 10000000, 101111111112]
    assert merge(left_half, right_half) == expected

def test_merge_with_all_left_smaller():
    """Test case where all elements in the left half are smaller than elements in the right half."""
    # FIX: Test a boundary condition where the first loop finishes entirely on the left side.
    left_half = [1, 2]
    right_half = [10, 20]
    expected = [1, 2, 10, 20]
    assert merge(left_half, right_half) == expected

def test_merge_with_all_right_smaller():
    """Test case where all elements in the right half are smaller than elements in the left half."""
    # FIX: Test a boundary condition where the first loop finishes entirely on the right side.