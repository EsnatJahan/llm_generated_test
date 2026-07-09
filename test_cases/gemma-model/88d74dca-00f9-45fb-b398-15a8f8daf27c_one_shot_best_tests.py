import pytest
from source_module import wiggle_sort

def test_wiggle_sort_example_case():
    """Tests the wiggle_sort function with the example case [0, 5, 3, 2, 2]."""
    input_list = [0, 5, 3, 2, 2]
    expected_output = [0, 5, 2, 3, 2]
    # Since wiggle_sort modifies the list in place and returns it, we check the return value.
    assert wiggle_sort(input_list) == expected_output

def test_wiggle_sort_empty_list():
    """Tests the wiggle_sort function with an empty list."""
    input_list = []
    expected_output = []
    assert wiggle_sort(input_list) == expected_output

def test_wiggle_sort_negative_integers():
    """Tests the wiggle_sort function with an array of negative integers."""
    input_list = [-2, -5, -45]
    expected_output = [-45, -2, -5]
    assert wiggle_sort(input_list) == expected_output

def test_wiggle_sort_negative_floats():
    """Tests the wiggle_sort function with an array of negative floats."""
    input_list = [-2.1, -5.68, -45.11]
    expected_output = [-45.11, -2.1, -5.68]
    assert wiggle_sort(input_list) == expected_output

def test_wiggle_sort_already_wiggle_sorted():
    """Tests a case where the input is already in a wiggle pattern (or close to it)."""
    # Input: [1, 2, 3, 4] -> Expected: [1, 3, 2, 4] or similar depending on implementation logic.
    # Let's trace the logic for [1, 2, 3, 4]:
    # i=1: nums[0]=1, nums[1]=2. 1 > 2 is False. No swap. nums=[1, 2, 3, 4]
    # i=2: nums[1]=2, nums[2]=3. 2 > 3 is False. No swap. nums=[1, 2, 3, 4]
    # i=3: nums[2]=3, nums[3]=4. 3 > 4 is False. No swap. nums=[1, 2, 3, 4]
    # The provided implementation seems to only swap if the condition is met.
    input_list = [1, 2, 3, 4]
    # Based on the implementation:
    # i=1: (1%2==1) == (nums[0] > nums[1]) => True == (1 > 2) => False. No swap.
    # i=2: (2%2==1) == (nums[1] > nums[2]) => False == (2 > 3) => False. No swap.
    # i=3: (3%2==1) == (nums[2] > nums[3]) => True == (3 > 4) => False. No swap.
    expected_output = [1, 2, 3, 4]
    assert wiggle_sort(input_list) == expected_output

def test_wiggle_sort_decreasing_start():
    """Tests a case starting with a decreasing sequence."""
    input_list = [5, 4, 3, 2, 1]
    # Trace for [5, 4, 3, 2, 1]:
    # i=1: (1) == (5 > 4) => True. Swap (5, 4) -> [4, 5, 3, 2, 1]
    # i=2: (0) == (5 > 3) => False. No swap. [4, 5, 3, 2, 1]
    # i=3: (1) == (3 > 2) => True. Swap (3, 2) -> [4, 5, 2, 3, 1]
    # i=4: (0) == (3 > 1) => False. No swap. [4, 5, 2, 3, 1]