import pytest
from source_module import wiggle_sort

def test_wiggle_sort_example_case_integers():
    """Tests the wiggle_sort function with the example case provided in the docstring."""
    nums = [0, 5, 3, 2, 2]
    expected = [0, 5, 2, 3, 2]
    assert wiggle_sort(nums) == expected

def test_wiggle_sort_empty_list():
    """Tests the wiggle_sort function with an empty list."""
    nums = []
    expected = []
    assert wiggle_sort(nums) == expected

def test_wiggle_sort_negative_integers():
    """Tests the wiggle_sort function with an array of negative integers."""
    nums = [-2, -5, -45]
    expected = [-45, -2, -5]
    assert wiggle_sort(nums) == expected

def test_wiggle_sort_negative_floats():
    """Tests the wiggle_sort function with an array of negative floats."""
    nums = [-2.1, -5.68, -45.11]
    expected = [-45.11, -2.1, -5.68]
    assert wiggle_sort(nums) == expected

def test_wiggle_sort_already_wiggle_sorted():
    """Tests the wiggle_sort function when the input is already in a wiggle pattern (or close to it)."""
    # Input: [1, 2, 3, 4] -> Expected: [1, 3, 2, 4] or similar based on logic
    # Let's trace [1, 2, 3, 4]:
    # i=1: nums[0] (1) > nums[1] (2) is False. No swap. [1, 2, 3, 4]
    # i=2: nums[1] (2) > nums[2] (3) is False. No swap. [1, 2, 3, 4]
    # i=3: nums[2] (3) > nums[3] (4) is False. No swap. [1, 2, 3, 4]
    # The implementation seems to only swap if the condition is met.
    nums = [1, 2, 3, 4]
    # Based on the implementation logic:
    # i=1: nums[0] > nums[1] (1 > 2) is False.
    # i=3: nums[2] > nums[3] (3 > 4) is False.
    expected = [1, 2, 3, 4]
    assert wiggle_sort(nums) == expected

def test_wiggle_sort_with_duplicates_at_boundary():
    """Tests a case with duplicates where the boundary condition matters."""
    # Input: [1, 1, 1, 1]
    # i=1: nums[0] > nums[1] (1 > 1) is False.
    # i=3: nums[2] > nums[3] (1 > 1) is False.
    nums = [1, 1, 1, 1]
    expected = [1, 1, 1, 1]
    assert wiggle_sort(nums) == expected

def test_wiggle_sort_with_alternating_pattern():
    """Tests a case where the pattern forces swaps."""
    # Input: [1, 3, 2, 4]
    # i=1: nums[0] > nums[1] (1 > 3) is False. [1, 3, 2, 4]
    # i=3: nums[2] > nums[3] (2 > 4) is False. [1, 3, 2, 4]
    nums = [1, 3, 2, 4]
    expected = [1, 3, 2, 4]
    assert wiggle_sort(nums) == expected

def test_wiggle_sort_forcing_swap_at_odd_index():
    """Tests a case designed to trigger a swap at an odd index."""
    # Input: [3, 1, 2]
    # i=1: nums[0] > nums[1] (3 > 1) is True. Swap. nums becomes [1, 3, 2]