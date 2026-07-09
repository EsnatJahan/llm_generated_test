import pytest
from source_module import three_sum

def test_three_sum_example_case_with_duplicates():
    """Tests the three_sum function with the example case provided in the docstring."""
    nums = [-1, 0, 1, 2, -1, -4]
    # The function sorts the input internally, so we pass the list as is.
    expected = [[-1, -1, 2], [-1, 0, 1]]
    result = three_sum(nums)
    assert result == expected

def test_three_sum_no_triplets():
    """Tests the three_sum function when no triplets sum up to zero."""
    nums = [1, 2, 3, 4]
    expected = []
    result = three_sum(nums)
    assert result == expected

def test_three_sum_empty_list():
    """Tests the three_sum function with an empty list."""
    nums = []
    expected = []
    result = three_sum(nums)
    assert result == expected

def test_three_sum_with_only_negatives():
    """Tests the three_sum function with a list containing only negative numbers."""
    nums = [-5, -4, -3, 1, 2, 3] # Sorted: [-5, -4, -3, 1, 2, 3]
    expected = []
    result = three_sum(nums)
    assert result == expected

def test_three_sum_with_zero_as_triplet_component():
    """Tests a case where zero is part of a valid triplet."""
    nums = [-2, 0, 1, 1, 2] # Sorted: [-2, 0, 1, 1, 2]
    # Triplet: [-2, 0, 2]
    expected = [[-2, 0, 2]]
    result = three_sum(nums)
    assert result == expected

def test_three_sum_with_multiple_zeroes():
    """Tests a case with multiple zeros."""
    nums = [-1, 0, 0, 1, 2] # Sorted: [-1, 0, 0, 1, 2]
    # Triplet: [-1, 0, 1] (using the first 0)
    # Triplet: [-1, 0, 1] (using the second 0)
    # Since the function handles uniqueness based on indices and then skips duplicates,
    # we expect one unique triplet based on values: [-1, 0, 1]
    expected = [[-1, 0, 1]]
    result = three_sum(nums)
    assert result == expected

def test_three_sum_boundary_case_just_enough_elements():
    """Tests a case with exactly three elements that sum to zero."""
    nums = [-1, 0, 1]
    expected = [[-1, 0, 1]]
    result = three_sum(nums)
    assert result == expected

def test_three_sum_boundary_case_no_solution_near_zero():
    """Tests a case where elements are close but no solution exists."""
    nums = [-1, 1, 2, 3]
    expected = []
    result = three_sum(nums)
    assert result == expected

def test_three_sum_with_large_numbers():
    """Tests a case with larger numbers that sum to zero."""
    nums = [-10, -5, 0, 5, 10]
    # Triplet: [-10, 0, 10], [-5, 0, 5]
    expected = [[-10, 0, 10], [-5, 0, 5]]
    result = three_sum(nums)
    assert result == expected

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import three_sum

def test_three_sum_example_case_with_duplicates():
    """
    Test case based on the provided doctest example with duplicates.
    This ensures the core logic handles duplicates correctly during triplet finding.
    """
    nums = [-1, 0, 1, 2, -1, -4]
    expected = [[-1, -1, 2], [-1, 0, 1]]
    # The function sorts the input internally, so we pass the list as is.
    assert three_sum(nums) == expected

def test_three_sum_no_triplets():
    """
    Test case for an array where no triplets sum to zero, based on the second doctest example.
    This covers the case where the loop completes without finding any solutions.
    """
    nums = [1, 2, 3, 4]
    expected = []
    assert three_sum(nums) == expected

def test_three_sum_empty_list():
    """
    Test case for an empty input list. This checks the initial loop range handling.
    """
    nums = []
    expected = []
    assert three_sum(nums) == expected

def test_three_sum_with_multiple_zeroes():
    """
    Test case to ensure the algorithm correctly handles multiple zeros in the input,
    especially when zero is part of a valid triplet.
    """
    nums = [-2, 0, 0, 0, 2]
    expected = [[-2, 0, 2]]
    assert three_sum(nums) == expected

def test_three_sum_with_only_negatives():
    """
    Test case specifically targeting the failing scenario: an array containing only negative numbers.
    This tests the two-pointer logic when the target sum (c) is positive.
    """
    nums = [-5, -3, -2, -1]
    expected = []
    assert three_sum(nums) == expected

def test_three_sum_with_zero_as_triplet_component():
    """
    Test case specifically targeting the failing scenario: an array where zero is a component
    of a valid triplet, ensuring the two-pointer search works correctly around zero.
    """
    nums = [-1, 0, 1, 2]
    expected = [[-1, 0, 1]]
    assert three_sum(nums) == expected

def test_three_sum_boundary_case_just_enough_elements():
    """
    Test case for a minimal array size that allows for one potential triplet.
    This checks the boundary conditions of the main loop range (len(nums) - 2).
    """
    nums = [-1, 0, 1]
    expected = [[-1, 0, 1]]
    assert three_sum(nums) == expected

def test_three_sum_with_duplicates_and_multiple_solutions():
    """
    Test case designed to stress the duplicate skipping logic within the while loops.
    This tests the inner logic that skips identical elements after finding a valid triplet.
    """
    # Sorted input: [-4, -1, -1, 0, 1, 2]
    nums = [-4, -1, -1, 0, 1, 2]
    # Expected triplets:
    # [-1, -1, 2] (i=1, nums[i]=-1)
    # [-1, 0, 1] (i=1, nums[i]=-1, second time)
    expected = [[-1, -1, 2], [-1, 0, 1]]
    assert three_sum(nums) == expected

def test_three_sum_complex_case_with_many_duplicates():
    """
    Test case to ensure robustness when there are many duplicates and multiple potential
    triplets exist, forcing repeated execution of the inner skipping logic.
    """
    # Sorted input: [-2, -2, 0, 0, 2, 2]
    nums = [-2, -2, 0, 0, 2, 2]
    expected = [[-2, 0, 2]]
    assert three_sum(nums) == expected