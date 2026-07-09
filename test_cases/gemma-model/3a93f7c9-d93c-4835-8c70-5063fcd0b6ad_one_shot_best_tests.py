from __future__ import annotations
import pytest
from source_module import maximum_non_adjacent_sum


def test_maximum_non_adjacent_sum_example_1():
    """Test case based on the first doctest example: [1, 2, 3] -> 4"""
    assert maximum_non_adjacent_sum([1, 2, 3]) == 4

def test_maximum_non_adjacent_sum_example_2():
    """Test case based on the second doctest example: [1, 5, 3, 7, 2, 2, 6] -> 18"""
    assert maximum_non_adjacent_sum([1, 5, 3, 7, 2, 2, 6]) == 18

def test_maximum_non_adjacent_sum_example_3_all_negative():
    """Test case based on the third doctest example: all negative numbers -> 0"""
    assert maximum_non_adjacent_sum([-1, -5, -3, -7, -2, -2, -6]) == 0

def test_maximum_non_adjacent_sum_example_4_mixed():
    """Test case based on the fourth doctest example: [499, 500, -3, -7, -2, -2, -6] -> 500"""
    assert maximum_non_adjacent_sum([499, 500, -3, -7, -2, -2, -6]) == 500

def test_maximum_non_adjacent_sum_empty_list():
    """Test case for an empty input list, expected output is 0."""
    assert maximum_non_adjacent_sum([]) == 0

def test_maximum_non_adjacent_sum_single_element():
    """Test case for a list with a single element."""
    assert maximum_non_adjacent_sum([42]) == 42

def test_maximum_non_adjacent_sum_positive_only():
    """Test case for a list containing only positive integers."""
    # [10, 5, 2, 7, 8] -> max(10+2+8, 10+7) = max(20, 17) = 20 (10, 2, 8)
    assert maximum_non_adjacent_sum([10, 5, 2, 7, 8]) == 20

def test_maximum_non_adjacent_sum_alternating_pattern():
    """Test case where the pattern alternates between large and small numbers."""
    # [10, 1, 10, 1, 10] -> max(10+10, 10+10) = 20
    assert maximum_non_adjacent_sum([10, 1, 10, 1, 10]) == 20

def test_maximum_non_adjacent_sum_with_zeros():
    """Test case including zeros in the list."""
    # [5, 0, 3, 0, 8] -> max(5+3+8, 5+0+8) = max(16, 13) = 16 (5, 3, 8)
    assert maximum_non_adjacent_sum([5, 0, 3, 0, 8]) == 16

def test_maximum_non_adjacent_sum_all_zeros():
    """Test case for a list containing only zeros."""
    assert maximum_non_adjacent_sum([0, 0, 0, 0]) == 0

def test_maximum_non_adjacent_sum_negative_and_positive():
    """Test case mixing positive and negative numbers."""
    # [5, -10, 8, -2]
    # max_including: 5
    # max_excluding: 0
    # num = -10: max_including = max(0 + (-10), 5) = 5. max_excluding = max(5, 0) = 5.
    # num = 8: max_including = max(5 + 8, 5) = 13. max_excluding = max(5, 5) = 5.
    # num = -2: max_including = max(5 + (-2), 13) = 13. max_excluding = max(13, 5) = 13.

# --- New tests from Iteration 2 ---
from __future__ import annotations
import pytest
from unittest.mock import patch
from source_module import maximum_non_adjacent_sum

def test_maximum_non_adjacent_sum_empty_list():
    """Test case for an empty list, which should return 0 based on the implementation."""
    # FIX: This test was likely already passing, but explicitly confirming the base case.
    assert maximum_non_adjacent_sum([]) == 0

def test_maximum_non_adjacent_sum_single_element():
    """Test case for a list with a single element."""
    # FIX: Confirming behavior for a list of size 1.
    assert maximum_non_adjacent_sum([42]) == 42

def test_maximum_non_adjacent_sum_positive_only():
    """Test case for a list containing only positive integers."""
    # FIX: Testing a simple sequence of positive numbers.
    assert maximum_non_adjacent_sum([1, 2, 3]) == 4

def test_maximum_non_adjacent_sum_example_2_complex():
    """Test case matching the second doctest example."""
    # FIX: Verifying the complex example provided in the docstring.
    assert maximum_non_adjacent_sum([1, 5, 3, 7, 2, 2, 6]) == 18

def test_maximum_non_adjacent_sum_example_3_all_negative():
    """Test case matching the third doctest example (all negative numbers)."""
    # FIX: Verifying the behavior when all numbers are negative. The max non-adjacent sum should be 0 (by picking nothing).
    assert maximum_non_adjacent_sum([-1, -5, -3, -7, -2, -2, -6]) == 0

def test_maximum_non_adjacent_sum_example_4_mixed_boundary():
    """Test case matching the fourth doctest example, checking boundary conditions around zero/negative numbers."""
    # FIX: Verifying the mixed case where a large positive number is followed by negatives.
    assert maximum_non_adjacent_sum([499, 500, -3, -7, -2, -2, -6]) == 500

def test_maximum_non_adjacent_sum_all_negative_and_zero():
    """Test case for a list containing only negative numbers and zero."""
    # FIX: Edge case: list containing only negative numbers and zero. Should return 0 if all are negative.
    assert maximum_non_adjacent_sum([-1, -2, -3, 0, -5]) == 0

def test_maximum_non_adjacent_sum_alternating_large_small():
    """Test case where the optimal choice alternates between large and small numbers."""
    # FIX: Testing a sequence designed to test the dynamic programming transition thoroughly.
    # [10, 1, 10, 1, 10] -> Max sum is 10 + 10 = 20 (indices 0 and 2)
    assert maximum_non_adjacent_sum([10, 1, 10, 1, 10]) == 20

def test_maximum_non_adjacent_sum_sequence_with_zero():
    """Test case specifically checking how zero affects the calculation."""
    # FIX: Testing a sequence containing zero to ensure it doesn't incorrectly reset the max_excluding path.
    # [5, 0, 5] -> Max sum is 5 (either index 0 or index 2).
    assert maximum_non_adjacent_sum([5, 0, 5]) == 5

def test_maximum_non_adjacent_sum_large_negative_start():
    """Test case where the first element is very negative, ensuring max_including starts correctly."""
    # FIX: Testing a list starting with a large negative number.
    # [-100, 1, 100] -> Max sum is 100 (by skipping -100 and taking 100)
    assert maximum_non_adjacent_sum([-100, 1, 100]) == 100

def test_maximum_non_adjacent_sum_long_sequence_with_alternating_positives():
    """Test case for a longer sequence to ensure the iterative logic holds over many steps."""
    # FIX: A longer sequence to stress the loop logic.
    # [1, 10, 1, 10, 1] -> Max sum