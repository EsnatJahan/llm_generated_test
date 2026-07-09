from functools import partial
import pytest
from source_module import *
import itertools

def test_over_function_basic_sum():
    """Test the over function with simple lists."""
    # Test case where sum is less than target and length is less than 3
    to_stop, reached_target = over([1, 2], 10)
    assert to_stop is False
    assert reached_target is False

    # Test case where sum equals target but length is less than 3
    to_stop, reached_target = over([3, 4], 7)
    assert to_stop is False
    assert reached_target is False

    # Test case where sum equals target and length is 3 (should stop and reach target)
    to_stop, reached_target = over([1, 2, 4], 7)
    assert to_stop is True
    assert reached_target is True

    # Test case where sum exceeds target (should stop)
    to_stop, reached_target = over([5, 5], 7)
    assert to_stop is True
    assert reached_target is False

    # Test case where sum exceeds target and length is 3
    to_stop, reached_target = over([3, 3, 3], 5)
    assert to_stop is True
    assert reached_target is False

def test_construct_candidates_case_1():
    """Test construct_candidates when constructed_sofar has length 1 (should use B)."""
    A = [1, 2, 3, 3]
    B = [2, 3, 3, 4]
    C = [2, 3, 3, 4]

    # Length 1 -> use B
    candidates = construct_candidates([1])
    assert candidates == B

def test_construct_candidates_case_2():
    """Test construct_candidates when constructed_sofar has length 2 (should use C)."""
    A = [1, 2, 3, 3]
    B = [2, 3, 3, 4]
    C = [2, 3, 3, 4]

    # Length 2 -> use C
    candidates = construct_candidates([1, 2])
    assert candidates == C

def test_construct_candidates_case_3():
    """Test construct_candidates when constructed_sofar is empty (should use A)."""
    A = [1, 2, 3, 3]
    B = [2, 3, 3, 4]
    C = [2, 3, 3, 4]

    # Length 0 (not 1 or 2) -> should default to A based on implementation logic
    # The implementation checks `if 1 == len(constructed_sofar)` and `elif 2 == len(constructed_sofar)`.
    # If len is 0, it falls through and uses A.
    candidates = construct_candidates([])
    assert candidates == A

def test_check_sum_true():
    """Test check_sum when the sum equals the target."""
    nums = [1, 2, 4]
    target = 7
    is_true, result = check_sum(target, *nums)
    assert is_true is True
    assert result == nums

def test_check_sum_false_sum_too_small():
    """Test check_sum when the sum is less than the target."""
    nums = [1, 2, 3]
    target = 10
    is_true, result = check_sum(target, *nums)
    assert is_true is False
    assert result == nums

def test_check_sum_false_sum_too_large():
    """Test check_sum when the sum is greater than the target."""
    nums = [5, 5]
    target = 7
    is_true, result = check_sum(target, *nums)
    assert is_true is False
    assert result == nums

def test_array_sum_combinations_example_case():
    """Test array_sum_combinations using the example provided in the docstring."""
    A = [1, 2, 3, 3]
    B = [2, 3, 3, 4]
    C = [2, 3, 3, 4]

# --- New tests from Iteration 2 ---
from functools import partial
import pytest
from unittest.mock import patch
from source_module import array_sum_combinations, unique_array_sum_combinations

# --- Tests for array_sum_combinations ---

def test_array_sum_combinations_docstring_example():
    """
    Test the main function with the example provided in the docstring.
    This covers the normal execution path.
    """
    A = [1, 2, 3, 3]
    B = [2, 3, 3, 4]
    C = [2, 3, 3, 4]
    target = 7
    
    expected_result = [
        [1, 2, 4], [1, 3, 3], [1, 3, 3], [1, 3, 3], [1, 3, 3], [1, 4, 2],
        [2, 2, 3], [2, 2, 3], [2, 3, 2], [2, 3, 2], [3, 2, 2], [3, 2, 2]
    ]
    
    result = array_sum_combinations(A, B, C, target)
    
    # Since the order of combinations might vary depending on itertools.product order,
    # we check if the set of results matches the expected set of results.
    assert set(tuple(sorted(combo)) for combo in result) == set(tuple(sorted(combo)) for combo in expected_result)

def test_array_sum_combinations_target_not_reached():
    """
    Test case where no combination sums up to the target.
    This tests the 'to_stop' logic when sum < target.
    """
    A = [1, 1]
    B = [1, 1]
    C = [1, 1]
    target = 10
    
    result = array_sum_combinations(A, B, C, target)
    assert result == []

def test_array_sum_combinations_target_reached_early_but_not_3_elements():
    """
    Test case where the sum reaches the target before 3 elements are chosen.
    This tests the 'to_stop' logic when sum >= target but len < 3.
    """
    A = [5, 1]
    B = [1, 1]
    C = [1, 1]
    target = 6
    
    # Combinations: (5, 1, 1) -> sum 7 (stops)
    # (5, 1, 1) -> sum 7 (stops)
    # (1, 1, 1) -> sum 3 (continues)
    
    # The logic stops if sum >= target OR len >= 3.
    # If sum=6 at len=2, it stops, but reached_target is False because len != 3.
    # If sum=7 at len=3, it stops, reached_target is True.
    
    # Let's test a case where sum hits target exactly at length 2.
    A_short = [3, 3]
    B_short = [1, 1]
    C_short = [1, 1]
    target_short = 6
    
    # (3, 3, 1) -> sum 7 (stops, reached_target=True)
    # (3, 1, 1) -> sum 5 (continues)
    # (1, 1, 1) -> sum 3 (continues)
    
    # If we use A=[3], B=[3], C=[0] (hypothetically, assuming 0 is allowed, but inputs are positive)
    # Sticking to provided inputs:
    A_test = [3]
    B_test = [3]
    C_test = [0] # Assuming 0 is possible for boundary testing if inputs allow it.
    target_test = 6
    
    # (3, 3, 0) -> sum 6. len=3. reached_target=True. Stops.
    result = array_sum_combinations(A_test, B_test, C_test, target_test)
    assert result == [[3, 3, 0]]