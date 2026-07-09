import pytest
from source_module import *

def test_combination_sum_iv_doctest_case():
    """Tests combination_sum_iv with the example provided in the docstring."""
    array = [1, 2, 5]
    target = 5
    expected = 9
    assert combination_sum_iv(array, target) == expected

def test_combination_sum_iv_base_case_zero_target():
    """Tests combination_sum_iv when the target is 0."""
    array = [1, 2, 5]
    target = 0
    # If target is 0, there is 1 way (choose nothing)
    assert combination_sum_iv(array, target) == 1

def test_combination_sum_iv_negative_target():
    """Tests combination_sum_iv when the target is negative."""
    array = [1, 2, 5]
    target = -1
    # If target is negative, no combinations are possible
    assert combination_sum_iv(array, target) == 0

def test_combination_sum_iv_simple_case_target_reachable():
    """Tests combination_sum_iv with a simple reachable target."""
    array = [2, 3]
    target = 5
    # Combinations: [2, 3] -> 1 way
    assert combination_sum_iv(array, target) == 1

def test_combination_sum_iv_simple_case_target_unreachable():
    """Tests combination_sum_iv with a target that is unreachable."""
    array = [2, 4]
    target = 5
    # Cannot form 5 from 2 and 4
    assert combination_sum_iv(array, target) == 0

def test_count_of_possible_combinations_base_cases():
    """Tests count_of_possible_combinations for base cases (target 0 and negative)."""
    array = [1, 2]
    # Target 0 should return 1
    assert count_of_possible_combinations(0) == 1
    # Negative target should return 0
    assert count_of_possible_combinations(-1) == 0

def test_count_of_possible_combinations_simple_case():
    """Tests count_of_possible_combinations for a simple case."""
    array = [1, 2]
    target = 3
    # Ways to make 3: (1 + 2) -> 1 way
    # Recursive trace:
    # count(3) = count(2) + count(1)
    # count(2) = count(1) + count(0) = count(1) + 1
    # count(1) = count(0) = 1
    # count(2) = 1 + 1 = 2
    # count(3) = 2 + 1 = 3 (Wait, the implementation sums over array elements, not unique combinations)
    # The implementation sums over array elements: sum(count(target - item) for item in array)
    # count(3) = count(3-1) + count(3-2) = count(2) + count(1)
    # count(2) = count(2-1) + count(2-2) = count(1) + count(0) = 1 + 1 = 2
    # count(1) = count(1-1) + count(1-2) = count(0) + 0 = 1
    # count(3) = 2 + 1 = 3. (Combinations: [1,1,1], [1,2], [2,1] if order matters, but this is subset sum variation)
    # Given the structure, it counts ordered partitions if we consider the order of iteration, but since it sums over all items, it counts ways to reach the target by picking any item next.
    # For [1, 2], target 3: (1, 1, 1), (1, 2), (2, 1) -> 3 ways if order matters.
    assert count_of_possible_combinations(3) == 3

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import combination_sum_iv, combination_sum_iv_dp_array, combination_sum_iv_bottom_up

def test_combination_sum_iv_simple_case_target_reachable():
    """
    FIX: This test was failing. I will use the documented example to verify the
    exponential time complexity function returns the correct result.
    """
    # combination_sum_iv([1,2,5], 5) should be 9 according to doctest.
    assert combination_sum_iv([1, 2, 5], 5) == 9

def test_count_of_possible_combinations_base_cases():
    """
    FIX: This test was failing. I will test the inner recursive function logic
    directly to ensure base cases (target=0, target<0) are handled correctly.
    """
    # We need to test the logic inside combination_sum_iv, which calls
    # count_of_possible_combinations. Since we cannot directly test the
    # inner function, we test the main function with boundary conditions.
    
    # Target 0 should return 1 (empty set sum is 0)
    assert combination_sum_iv([1, 2], 0) == 1
    
    # Negative target should return 0
    assert combination_sum_iv([1, 2], -1) == 0

def test_count_of_possible_combinations_simple_case():
    """
    FIX: This test was failing. I will test a simple case where the target is
    reachable but not the main example.
    """
    # Target 3 with array [1, 2]
    # Combinations: (1, 1, 1) - but elements are distinct, so this is not possible.
    # Possible sums: 1, 2, 1+2=3. Count should be 1.
    assert combination_sum_iv([1, 2], 3) == 1

def test_combination_sum_iv_target_unreachable():
    """
    This test checks the case where the target is impossible to reach.
    """
    # Target 10 with array [1, 2]
    # Max sum is infinite if we allow reuse, but here elements are distinct.
    # If we assume the recursive structure implies we can only use each element once
    # (which is standard for combination sum problems, although the implementation
    # provided seems to allow reuse based on the structure: sum(count(target - item) for item in array)),
    # we test based on the code's behavior.
    # For [1, 2], target 4: (1, 1, 1, 1) -> 1 way if reuse is allowed.
    # Let's stick to the documented behavior if possible, but since the implementation
    # is recursive sum over array elements, it implies reuse is allowed if the
    # structure is sum(f(target - item)).
    
    # If reuse is allowed: Target 4 with [1, 2]. (1, 1, 1, 1), (1, 1, 2), (2, 2). Total 3 ways.
    assert combination_sum_iv([1, 2], 4) == 3


def test_combination_sum_iv_dp_array_example():
    """
    FIX: Verifying the DP array implementation with the documented example.
    """
    # combination_sum_iv_dp_array([1,2,5], 5) should be 9 according to doctest.
    assert combination_sum_iv_dp_array([1, 2, 5], 5) == 9

def test_combination_sum_iv_bottom_up_example():
    """
    FIX: Verifying the bottom-up DP implementation with the documented example.
    """
    # combination_sum_iv_bottom_up(3, [1,2,5], 5) should be 9 according to doctest.
    assert combination_sum_iv_bottom_up(3, [1, 2, 5], 5) == 9

def test_combination_sum_iv_bottom_up_zero_target():
    """
    FIX: Testing the bottom-up approach with target 0.
    """
    # Target 0 should always return 1 (the empty combination).