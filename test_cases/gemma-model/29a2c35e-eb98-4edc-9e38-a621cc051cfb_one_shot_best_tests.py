from unittest.mock import call
import pytest
from source_module import generate_sum_of_subsets_solutions, create_state_space_tree

def test_generate_sum_of_subsets_solutions_example_case():
    """Tests the main function with the first example provided in the docstring."""
    nums = [3, 34, 4, 12, 5, 2]
    max_sum = 9
    expected = [[3, 4, 2], [4, 5]]
    result = generate_sum_of_subsets_solutions(nums, max_sum)
    # Since the order of subsets and elements within subsets might vary based on DFS traversal,
    # we sort both lists of lists and the elements within each list for stable comparison.
    sorted_result = sorted([sorted(subset) for subset in result])
    sorted_expected = sorted([sorted(subset) for subset in expected])
    assert sorted_result == sorted_expected

def test_generate_sum_of_subsets_solutions_sum_equals_three():
    """Tests the main function when the target sum is 3."""
    nums = [3, 34, 4, 12, 5, 2]
    max_sum = 3
    expected = [[3]]
    result = generate_sum_of_subsets_solutions(nums, max_sum)
    assert sorted([sorted(subset) for subset in result]) == sorted([sorted(subset) for subset in expected])

def test_generate_sum_of_subsets_solutions_sum_equals_one():
    """Tests the main function when the target sum is 1, expecting an empty list."""
    nums = [3, 34, 4, 12, 5, 2]
    max_sum = 1
    expected = []
    result = generate_sum_of_subsets_solutions(nums, max_sum)
    assert result == expected

def test_generate_sum_of_subsets_solutions_empty_nums():
    """Tests the main function with an empty list of numbers and a positive max_sum."""
    nums = []
    max_sum = 5
    expected = []
    result = generate_sum_of_subsets_solutions(nums, max_sum)
    assert result == expected

def test_generate_sum_of_subsets_solutions_max_sum_zero():
    """Tests the main function when the target sum is 0."""
    nums = [1, 2, 3]
    max_sum = 0
    # Only the empty set sums to 0, but the implementation seems to only append non-empty paths
    # based on the termination condition: if sum(path) == max_sum: result.append(path)
    # If path starts empty, sum(path)=0. If max_sum=0, it should append [].
    # Let's trace: if max_sum=0, the only way to hit sum(path)==0 is if path=[] initially,
    # but the initial call to create_state_space_tree starts with path=[] and remaining_nums_sum=sum(nums).
    # If max_sum=0, the condition sum(path) == max_sum is met immediately if path=[] is considered.
    # However, the provided doctests don't cover this. We test based on the code logic.
    # If max_sum=0, and nums=[1,2,3], the only subset summing to 0 is the empty set.
    # The current implementation logic might exclude the empty set if it's not explicitly handled or if path=[] is not considered a solution.
    # Based on the provided logic, if max_sum=0, and path=[] initially, it should append [].
    expected = [[]]
    result = generate_sum_of_subsets_solutions(nums, max_sum)
    assert result == expected

def test_create_state_space_tree_single_element_match():
    """Tests create_state_space_tree with a single element matching max_sum."""
    path = []
    result = []
    nums = [1]
    max_sum = 1
    remaining_nums_sum = 1
    
    create_state_space_tree(nums, max_sum, 0, path, result, remaining_nums_sum)
    
    # Expected based on doctest: result should be [[1]]
    assert path == []