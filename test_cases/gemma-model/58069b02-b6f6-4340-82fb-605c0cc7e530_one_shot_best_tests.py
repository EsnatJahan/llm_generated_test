from itertools import combinations
import pytest
from source_module import pairs_with_sum

def test_pairs_with_sum_example_one():
    """Test case based on the first doctest example."""
    arr = [1, 5, 7, 1]
    req_sum = 6
    # Pairs are (1, 5) and (5, 1) from indices (0, 1), (0, 3), (3, 1), (3, 0) if we consider indices,
    # but combinations treats elements by value/position.
    # Combinations: (1_idx0, 5_idx1) -> 6; (1_idx0, 7_idx2) -> 8; (1_idx0, 1_idx3) -> 2;
    # (5_idx1, 7_idx2) -> 12; (5_idx1, 1_idx3) -> 6; (7_idx2, 1_idx3) -> 8
    # The combinations function generates unique index pairs.
    # arr = [1_a, 5_b, 7_c, 1_d]
    # Pairs summing to 6: (1_a, 5_b) and (1_d, 5_b)
    assert pairs_with_sum(arr, req_sum) == 2

def test_pairs_with_sum_all_ones():
    """Test case where all elements are the same and the sum is achievable."""
    arr = [1, 1, 1, 1, 1, 1, 1, 1]
    req_sum = 2
    # Number of ways to choose 2 items from 8 items: C(8, 2) = 8 * 7 / 2 = 28
    assert pairs_with_sum(arr, req_sum) == 28

def test_pairs_with_sum_complex_case():
    """Test case based on the third doctest example."""
    arr = [1, 7, 6, 2, 5, 4, 3, 1, 9, 8]
    req_sum = 7
    # Pairs summing to 7:
    # (1, 6), (1, 6) -> 2 pairs involving 6
    # (1, 6) -> (arr[0], arr[2])
    # (2, 5)
    # (3, 4)
    # (8, -1) - none
    # (1, 6) -> (arr[7], arr[2])
    # (1, 6) -> (arr[7], arr[2]) - Wait, the elements are distinct positions.
    # arr: [1, 7, 6, 2, 5, 4, 3, 1, 9, 8]
    # Pairs:
    # (1, 6): (arr[0], arr[2]), (arr[7], arr[2]) -> 2
    # (2, 5): (arr[3], arr[4]) -> 1
    # (3, 4): (arr[6], arr[5]) -> 1
    # Total: 4
    assert pairs_with_sum(arr, req_sum) == 4

def test_pairs_with_sum_no_pairs_found():
    """Test case where no pairs sum up to the required sum."""
    arr = [1, 2, 3, 4]
    req_sum = 10
    assert pairs_with_sum(arr, req_sum) == 0

def test_pairs_with_sum_empty_array():
    """Test case with an empty input array."""
    arr = []
    req_sum = 5
    assert pairs_with_sum(arr, req_sum) == 0

def test_pairs_with_sum_single_element_array():
    """Test case with an array containing only one element (no pairs possible)."""
    arr = [10]
    req_sum = 20
    assert pairs_with_sum(arr, req_sum) == 0

def test_pairs_with_sum_negative_numbers():
    """Test case involving negative numbers and a positive sum."""
    arr = [-1, 5, 6, -2]
    req_sum = 4
    #