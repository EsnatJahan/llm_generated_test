from __future__ import annotations
import pytest
from source_module import maximum_non_adjacent_sum

def test_maximum_non_adjacent_sum_empty_list():
    """Test case for an empty input list, which should return 0."""
    assert maximum_non_adjacent_sum([]) == 0

def test_maximum_non_adjacent_sum_simple_positive():
    """Test case based on doctest: [1, 2, 3] should yield 4 (1 + 3 or 2)."""
    assert maximum_non_adjacent_sum([1, 2, 3]) == 4

def test_maximum_non_adjacent_sum_complex_positive():
    """Test case based on doctest: [1, 5, 3, 7, 2, 2, 6] should yield 18 (5 + 7 + 6 or 5 + 3 + 2 + 8? No, 5+7+6=18 or 1+3+2+6=12. Max is 5+7+6=18)."""
    assert maximum_non_adjacent_sum([1, 5, 3, 7, 2, 2, 6]) == 18

def test_maximum_non_adjacent_sum_all_negative():
    """Test case based on doctest: All negative numbers should result in 0 (by choosing an empty set, or the logic handles it)."""
    assert maximum_non_adjacent_sum([-1, -5, -3, -7, -2, -2, -6]) == 0

def test_maximum_non_adjacent_sum_mixed_positive_negative():
    """Test case based on doctest: [499, 500, -3, -7, -2, -2, -6] should yield 500 (choosing 500)."""
    assert maximum_non_adjacent_sum([499, 500, -3, -7, -2, -2, -6]) == 500

def test_maximum_non_adjacent_sum_single_element():
    """Test case for a list with a single element."""
    assert maximum_non_adjacent_sum([42]) == 42

def test_maximum_non_adjacent_sum_two_elements_positive():
    """Test case for two positive elements."""
    assert maximum_non_adjacent_sum([10, 5]) == 10

def test_maximum_non_adjacent_sum_two_elements_negative():
    """Test case for two negative elements. The result should be the maximum of the two, or 0 if the logic favors 0."""
    # max_including starts at nums[0] (e.g., -5). max_excluding starts at 0.
    # Iteration 1 (num=nums[1]=-3):
    # max_including = 0 + (-3) = -3
    # max_excluding = max(-5, 0) = 0
    # Returns max(0, -3) = 0.
    assert maximum_non_adjacent_sum([-5, -3]) == 0

def test_maximum_non_adjacent_sum_two_elements_mixed():
    """Test case for two mixed elements."""
    # [10, -5]. max_including=10, max_excluding=0.
    # Iteration 1 (num=-5):
    # max_including = 0 + (-5) = -5
    # max_excluding = max(10, 0) = 10
    # Returns max(10, -5) = 10.
    assert maximum_non_adjacent_sum([10, -5]) == 10

def test_maximum_non_adjacent_sum_alternating_pattern():
    """Test case for an alternating pattern where skipping yields a better result."""
    # [10, -100, 5]
    # Start: max_including=10, max_excluding=0
    # num=-100: max_including = 0 + (-100) = -100. max_excluding = max(10, 0) = 10.
    # num=5: max_including = 10 + 5 = 15. max_excluding = max(-100, 10) = 10.
    # Returns max(10, 15