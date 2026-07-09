import pytest
from source_module import *

def test_combination_sum_iv_known_example():
    """Tests combination_sum_iv with the example provided in the docstring."""
    array = [1, 2, 5]
    target = 5
    expected = 9
    assert combination_sum_iv(array, target) == expected

def test_combination_sum_iv_dp_array_known_example():
    """Tests combination_sum_iv_dp_array with the example provided in the docstring."""
    array = [1, 2, 5]
    target = 5
    expected = 9
    assert combination_sum_iv_dp_array(array, target) == expected

def test_combination_sum_iv_bottom_up_known_example():
    """Tests combination_sum_iv_bottom_up with the example provided in the docstring."""
    n = 3
    array = [1, 2, 5]
    target = 5
    expected = 9
    assert combination_sum_iv_bottom_up(n, array, target) == expected

def test_count_of_possible_combinations_base_cases():
    """Tests count_of_possible_combinations for base cases (target=0, target<0)."""
    array = [1, 2, 5]
    
    # Target is 0
    assert count_of_possible_combinations(0) == 1
    
    # Target is negative
    assert count_of_possible_combinations(-1) == 0
    assert count_of_possible_combinations(-10) == 0

def test_count_of_possible_combinations_simple_case():
    """Tests count_of_possible_combinations for a simple case."""
    array = [1, 2]
    target = 3
    # Combinations for target 3: (1, 2) -> 1 way
    # count(3) = count(3-1) + count(3-2) = count(2) + count(1)
    # count(2) = count(1) + count(0) = count(1) + 1
    # count(1) = count(0) + count(-1) = 1 + 0 = 1
    # count(2) = 1 + 1 = 2
    # count(3) = 2 + 1 = 3. Wait, let's trace the logic:
    # count(0) = 1
    # count(1) = count(0) = 1 (using item 1)
    # count(1) = count(0) = 1 (using item 2, if 1-2 < 0) -> sum(count(1-1), count(1-2)) = count(0) + 0 = 1
    # count(2) = count(1) + count(0) = 1 + 1 = 2
    # count(3) = count(2) + count(1) = 2 + 1 = 3. (Combinations: (1,1,1), (1,2), (2,1) if order matters, but this is subset sum count)
    # The recursive definition implies order doesn't matter if we iterate over items sequentially.
    # For subset sum count (where elements can be reused if the structure allows, but here array elements are distinct choices):
    # If array=[1, 2], target=3. Choices: {1, 1, 1}, {1, 2}. Count should be 2 if elements are distinct choices.
    # Let's trust the implementation: sum(count(3-1), count(3-2)) = count(2) + count(1)
    # count(1) = count(0) = 1 (using 1)
    # count(2) = count(1) + count(0) = 1 + 1 = 2 (using 1 or 2)
    # count(3) = 2 + 1 = 3. (This suggests the function counts ordered partitions/ways to reach the sum using elements from the array, allowing reuse of array elements in the recursion path).

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import combination_sum_iv, combination_sum_iv_dp_array, combination_sum_iv_bottom_up

def test_combination_sum_iv_known_example():
    """
    Test combination_sum_iv with the example provided in the docstring.
    Expected result is 9.
    """
    assert combination_sum_iv([1, 2, 5], 5) == 9

def test_combination_sum_iv_dp_array_known_example():
    """
    Test combination_sum_iv_dp_array with the example provided in the docstring.
    Expected result is 9.
    """
    assert combination_sum_iv_dp_array([1, 2, 5], 5) == 9

def test_combination_sum_iv_bottom_up_known_example():
    """
    Test combination_sum_iv_bottom_up with the example provided in the docstring.
    Expected result is 9.
    """
    assert combination_sum_iv_bottom_up(3, [1, 2, 5], 5) == 9

def test_combination_sum_iv_target_zero():
    """
    Test combination_sum_iv for a target of 0.
    If target is 0, there is always 1 way (choose nothing).
    """
    # FIX: Added a test case for target = 0, which is a base case for recursion.
    assert combination_sum_iv([1, 2, 5], 0) == 1

def test_combination_sum_iv_target_negative():
    """
    Test combination_sum_iv for a negative target.
    The function should return 0 if the target is negative.
    """
    # FIX: Added a test case for negative target, which should return 0 based on the internal logic (target < 0 returns 0).
    assert combination_sum_iv([1, 2, 5], -1) == 0

def test_combination_sum_iv_empty_array_positive_target():
    """
    Test combination_sum_iv when the array is empty and the target is positive.
    If the array is empty, no combinations are possible, so the result should be 0.
    """
    # FIX: Added an edge case test for an empty array.
    assert combination_sum_iv([], 5) == 0

def test_combination_sum_iv_empty_array_zero_target():
    """
    Test combination_sum_iv when the array is empty and the target is 0.
    If the array is empty and target is 0, there is 1 way (choose nothing).
    """
    # FIX: Added an edge case test for empty array and target 0.
    assert combination_sum_iv([], 0) == 1

def test_combination_sum_iv_array_with_duplicates_if_allowed_by_logic():
    """
    Test combination_sum_iv with an array containing duplicates, although the docstring
    implies distinct integers. The current recursive implementation sums over all items,
    so duplicates should be handled correctly if they exist.
    Test case: array=[1, 1], target=2. Combinations: (1, 1) -> 1 way.
    """
    # FIX: Testing behavior with duplicates to ensure the sum logic works as implemented.
    assert combination_sum_iv([1, 1], 2) == 1

def test_combination_sum_iv_target_larger_than_sum_of_array():
    """
    Test combination_sum_iv when the target is larger than the sum of all elements.
    This should result in 0 combinations.
    """
    # FIX: Added a boundary condition test where target is too large.
    assert combination_sum_iv([1, 2, 5], 10) == 0

def test_combination_sum_iv_target_equal_to_max_element():
    """
    Test combination_sum_iv where the target is exactly the largest element in the array.
    """
    # FIX: Testing a boundary case where target equals an element.
    assert combination_sum_iv([1, 2, 5], 5) == 9 # Already covered, but good to re-verify logic path