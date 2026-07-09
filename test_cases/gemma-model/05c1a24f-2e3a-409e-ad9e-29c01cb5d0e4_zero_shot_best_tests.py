from itertools import combinations
import pytest
from source_module import find_triplets_with_0_sum, find_triplets_with_0_sum_hashing

def test_find_triplets_with_0_sum_standard_case():
    """Tests find_triplets_with_0_sum with a mixed list of numbers."""
    nums = [-1, 0, 1, 2, -1, -4]
    expected = [[-1, -1, 2], [-1, 0, 1]]
    result = find_triplets_with_0_sum(nums)
    # Since the implementation sorts the combinations and then sorts the resulting list of lists,
    # we need to ensure the order matches the expected output structure if possible,
    # but the core requirement is that the set of triplets matches.
    # The implementation uses sorted({abc for abc in combinations(sorted(nums), 3) if not sum(abc)})
    # which implies the output order depends on the sorted combination generation.
    
    # We sort both lists of lists for robust comparison if the order isn't strictly defined by the implementation details.
    sorted_result = sorted([sorted(t) for t in result])
    sorted_expected = sorted([sorted(t) for t in expected])
    
    assert sorted_result == sorted_expected

def test_find_triplets_with_0_sum_empty_list():
    """Tests find_triplets_with_0_sum with an empty input list."""
    nums = []
    expected = []
    result = find_triplets_with_0_sum(nums)
    assert result == expected

def test_find_triplets_with_0_sum_zeros():
    """Tests find_triplets_with_0_sum with a list containing only zeros."""
    nums = [0, 0, 0]
    expected = [[0, 0, 0]]
    result = find_triplets_with_0_sum(nums)
    assert result == expected

def test_find_triplets_with_0_sum_complex_case():
    """Tests find_triplets_with_0_sum with a more complex list."""
    nums = [1, 2, 3, 0, -1, -2, -3]
    # Expected based on doctest: [[-3, 0, 3], [-3, 1, 2], [-2, -1, 3], [-2, 0, 2], [-1, 0, 1]]
    expected = [[-3, 0, 3], [-3, 1, 2], [-2, -1, 3], [-2, 0, 2], [-1, 0, 1]]
    result = find_triplets_with_0_sum(nums)
    
    # Sort both lists of lists for comparison robustness
    sorted_result = sorted([sorted(t) for t in result])
    sorted_expected = sorted([sorted(t) for t in expected])
    
    assert sorted_result == sorted_expected

def test_find_triplets_with_0_sum_hashing_standard_case():
    """Tests find_triplets_with_0_sum_hashing with a mixed list of numbers."""
    arr = [-1, 0, 1, 2, -1, -4]
    # Expected based on doctest: [[-1, 0, 1], [-1, -1, 2]]
    expected = [[-1, 0, 1], [-1, -1, 2]]
    result = find_triplets_with_0_sum_hashing(arr)
    
    # Sort both lists of lists for comparison robustness
    sorted_result = sorted([sorted(t) for t in result])
    sorted_expected = sorted([sorted(t) for t in expected])
    
    assert sorted_result == sorted_expected

def test_find_triplets_with_0_sum_hashing_empty_list():
    """Tests find_triplets_with_0_sum_hashing with an empty input list."""
    arr = []
    expected = []
    result = find_triplets_with_0_sum_hashing(arr)
    assert result == expected