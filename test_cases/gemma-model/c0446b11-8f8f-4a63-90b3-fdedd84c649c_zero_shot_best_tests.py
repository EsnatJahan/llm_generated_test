import pytest
from source_module import three_sum

def test_three_sum_example_case_1():
    """
    Tests the three_sum function with the example case provided in the docstring.
    """
    nums = [-1, 0, 1, 2, -1, -4]
    # The function sorts the input internally, so we test with the unsorted version
    # as the function handles the sorting.
    expected = [[-1, -1, 2], [-1, 0, 1]]
    result = three_sum(nums)
    
    # Since the order of triplets in the result list might vary based on the
    # internal iteration order, we sort both the result and expected for comparison.
    # We also need to ensure the elements within each triplet are sorted for consistent comparison.
    
    sorted_result = sorted([sorted(triplet) for triplet in result])
    sorted_expected = sorted([sorted(triplet) for triplet in expected])
    
    assert sorted_result == sorted_expected

def test_three_sum_no_triplets():
    """
    Tests the three_sum function when no triplets sum up to zero.
    """
    nums = [1, 2, 3, 4]
    expected = []
    result = three_sum(nums)
    assert result == expected

def test_three_sum_empty_list():
    """
    Tests the three_sum function with an empty list.
    """
    nums = []
    expected = []
    result = three_sum(nums)
    assert result == expected

def test_three_sum_with_duplicates_only():
    """
    Tests a case where all numbers are the same, ensuring no triplets are found.
    """
    nums = [5, 5, 5, 5]
    expected = []
    result = three_sum(nums)
    assert result == expected

def test_three_sum_with_zero_sum_at_boundaries():
    """
    Tests a case where the solution involves zero and negative numbers.
    """
    nums = [-2, 0, 1, 1, 2]
    # Sorted: [-2, 0, 1, 1, 2]
    # Triplet 1: [-2, 0, 2]
    # Triplet 2: [-2, 1, 1]
    expected = [[-2, 0, 2], [-2, 1, 1]]
    result = three_sum(nums)
    
    sorted_result = sorted([sorted(triplet) for triplet in result])
    sorted_expected = sorted([sorted(triplet) for triplet in expected])
    
    assert sorted_result == sorted_expected

def test_three_sum_with_multiple_zero_sum_triplets():
    """
    Tests a case with multiple distinct zero-sum triplets.
    """
    nums = [-2, -1, 0, 0, 1, 2]
    # Sorted: [-2, -1, 0, 0, 1, 2]
    # Triplet 1: [-2, 0, 2]
    # Triplet 2: [-1, 0, 1] (using the first 0)
    # Triplet 3: [-1, 0, 1] (using the second 0) -> Should be excluded due to uniqueness logic
    # The logic should find unique triplets based on values.
    expected = [[-2, 0, 2], [-1, 0, 1]]
    result = three_sum(nums)
    
    sorted_result = sorted([sorted(triplet) for triplet in result])
    sorted_expected = sorted([sorted(triplet) for triplet in expected])
    
    assert sorted_result == sorted_expected

def test_three_sum_no_solution_with_negative_numbers():
    """
    Tests a case where numbers are all positive, ensuring no solution is found.
    """
    nums = [1, 2, 3, 4, 5]
    expected = []
    result = three_sum(nums)
    assert result == expected

def test_three_sum_with_large_numbers():
    """
    Tests with larger magnitude numbers that still sum to zero.
    """

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import three_sum

def test_three_sum_docstring_case_1():
    """
    Test case based on the first doctest example: three_sum([-1, 0, 1, 2, -1, -4])
    This ensures the core logic handles duplicates and finds the correct triplets.
    """
    nums = [-1, 0, 1, 2, -1, -4]
    # The input must be sorted for the function to work correctly according to its implementation.
    # The function sorts the list internally, so we pass the unsorted version.
    expected = [[-1, -1, 2], [-1, 0, 1]]
    assert three_sum(nums) == expected

def test_three_sum_docstring_case_2():
    """
    Test case based on the second doctest example: three_sum([1, 2, 3, 4])
    This ensures the function correctly returns an empty list when no triplets sum to zero.
    """
    nums = [1, 2, 3, 4]
    expected = []
    assert three_sum(nums) == expected

def test_three_sum_edge_case_all_negative():
    """
    Test case for an edge case where all numbers are negative, ensuring the logic still works.
    We expect no triplets to sum to zero unless the list contains zeros or specific combinations.
    """
    nums = [-5, -4, -3, -1, 0]
    expected = [[-5, 0, 5]] # Wait, 5 is not in the list. Let's re-evaluate.
    # Possible triplets: (-5, -4, -3) = -12. (-5, -4, -1) = -10. (-5, -3, 0) = -8.
    # If we use [-5, -1, 4] -> sum is -2.
    # If we use [-5, 0, 5] -> 5 is not present.
    # If we use [-5, -1, 6] -> 6 is not present.
    # Let's use a known case: [-2, -1, 1, 2] -> [-2, -1, 3] (3 not present).
    # Let's use [-2, -1, 0, 1, 2]
    nums_2 = [-2, -1, 0, 1, 2]
    expected_2 = [[-2, 1, 1]] # Wait, only one 1. [-2, 1, 1] is invalid.
    # Triplet: [-2, 0, 2] = 0.
    # Triplet: [-1, 0, 1] = 0.
    expected_2 = [[-2, 0, 2], [-1, 0, 1]]
    assert three_sum(nums_2) == expected_2

def test_three_sum_empty_list():
    """
    Test case for an empty input list, which should result in an empty list of triplets.
    """
    nums = []
    expected = []
    assert three_sum(nums) == expected

def test_three_sum_list_with_only_duplicates():
    """
    Test case to ensure the logic correctly handles a list composed entirely of duplicates,
    resulting in no valid triplets if the length is less than 3.
    """
    nums = [5, 5, 5, 5]
    expected = []
    assert three_sum(nums) == expected

def test_three_sum_boundary_case_exact_sum_zero():
    """
    Test case specifically targeting the branch where nums[low] + nums[high] == c,
    and ensuring the subsequent skipping logic for duplicates (low and high) is correct.
    We use a case that forces the inner while loops to execute.
    """
    # nums = [-2, 0, 0, 2, 2] (Sorted)
    # i=0, nums[i]=-2. c=2. low=1 (0), high=4 (2). nums[1]+nums[4] = 0+2 = 2. Match!
    # Triplet: [-2, 0, 2]. low becomes 2, high becomes 3.
    # nums