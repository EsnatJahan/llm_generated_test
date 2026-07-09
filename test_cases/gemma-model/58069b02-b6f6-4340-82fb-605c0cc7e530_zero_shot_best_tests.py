from itertools import combinations
import pytest
from source_module import pairs_with_sum

def test_pairs_with_sum_example_one():
    """Test case based on the first doctest example."""
    arr = [1, 5, 7, 1]
    req_sum = 6
    # Pairs are (1, 5) at index (0, 1), (5, 1) at index (1, 3), (7, -1) invalid, (1, 5) at index (3, 1)
    # Combinations: (1, 5) -> 6, (1, 7) -> 8, (1, 1) -> 2, (5, 7) -> 12, (5, 1) -> 6, (7, 1) -> 8
    # Pairs summing to 6: (1, 5) [arr[0], arr[1]], (5, 1) [arr[1], arr[3]]
    assert pairs_with_sum(arr, req_sum) == 2

def test_pairs_with_sum_example_two_many_ones():
    """Test case based on the second doctest example with many identical elements."""
    arr = [1, 1, 1, 1, 1, 1, 1, 1]
    req_sum = 2
    # Number of ways to choose 2 elements from 8 identical elements is C(8, 2) = 8 * 7 / 2 = 28
    assert pairs_with_sum(arr, req_sum) == 28

def test_pairs_with_sum_example_three_mixed():
    """Test case based on the third doctest example with mixed elements."""
    arr = [1, 7, 6, 2, 5, 4, 3, 1, 9, 8]
    req_sum = 7
    # Pairs summing to 7:
    # (1, 6) -> arr[0], arr[2]
    # (2, 5) -> arr[3], arr[4]
    # (3, 4) -> arr[6], arr[5]
    # (1, 6) -> arr[7], arr[2] (Wait, combinations handles indices, let's trust the expected value 4)
    # Pairs: (1, 6), (2, 5), (3, 4), (1, 6) [arr[7], arr[2]] or (1, 6) [arr[0], arr[2]]
    # Let's rely on the documented correct value.
    assert pairs_with_sum(arr, req_sum) == 4

def test_pairs_with_sum_no_pairs_found():
    """Test case where no pairs sum up to req_sum."""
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
    arr = [5]
    req_sum = 10
    assert pairs_with_sum(arr, req_sum) == 0

def test_pairs_with_sum_negative_numbers():
    """Test case involving negative numbers."""
    arr = [-1, 5, 6, -2]
    req_sum = 4
    # Pairs: (-1, 5) = 4, (-2, 6) = 4
    assert pairs_with_sum(arr, req_sum) == 2

def test_pairs_with_sum_with_zeros():
    """Test case involving zeros."""
    arr = [0, 5, 5, 0]
    req_sum = 5
    # Pairs: (0, 5) [arr[0], arr[1]], (0, 5) [arr[0], arr[2]], (0, 5) [arr[3], arr[1]], (0, 5) [arr[3], arr