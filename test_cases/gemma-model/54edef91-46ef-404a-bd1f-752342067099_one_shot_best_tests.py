import pytest
from source_module import three_sum

def test_three_sum_example_case():
    """
    Tests the provided example case: S = [-1, 0, 1, 2, -1, -4]
    Expected triplets: (-1, 0, 1) and (-1, -1, 2)
    """
    array = [-1, 0, 1, 2, -1, -4]
    expected = {
        (-1, 0, 1),
        (-1, -1, 2)
    }
    result = three_sum(array)
    assert result == expected

def test_three_sum_no_triplets():
    """
    Tests an array where no three elements sum to zero.
    """
    array = [1, 2, 3, 4, 5]
    expected = set()
    result = three_sum(array)
    assert result == expected

def test_three_sum_with_zeros():
    """
    Tests an array containing zeros where a triplet sums to zero.
    """
    array = [-2, 0, 2, 1, -1]
    expected = {(-2, 0, 2), (-1, 0, 1)}
    result = three_sum(array)
    # Since the function returns a set of tuples, the order within the tuple might vary
    # but the elements must match. We check if the set of resulting tuples matches.
    assert set(result) == expected

def test_three_sum_with_duplicates_and_multiple_solutions():
    """
    Tests an array with duplicates and multiple valid triplets, ensuring uniqueness in the result set.
    """
    array = [-1, -1, 0, 1, 2, -1]
    # Sorted: [-1, -1, -1, 0, 1, 2]
    # Triplets:
    # (-1, -1, 2) -> Index 0, 1, 5 (or similar)
    # (-1, 0, 1) -> Index 0, 3, 4 (or similar)
    # (-1, 0, 1) -> Index 1, 3, 4 (or similar)
    expected = {
        (-1, -1, 2),
        (-1, 0, 1)
    }
    result = three_sum(array)
    assert set(result) == expected

def test_three_sum_boundary_case_negative_only():
    """
    Tests an array containing only negative numbers, where no sum can be zero.
    """
    array = [-5, -4, -3, -2, -1]
    expected = set()
    result = three_sum(array)
    assert result == expected

def test_three_sum_boundary_case_positive_only():
    """
    Tests an array containing only positive numbers, where no sum can be zero.
    """
    array = [1, 2, 3, 4, 5]
    expected = set()
    result = three_sum(array)
    assert result == expected

def test_three_sum_edge_case_empty_array():
    """
    Tests behavior with an empty input array.
    """
    array = []
    expected = set()
    result = three_sum(array)
    assert result == expected

def test_three_sum_edge_case_too_small_array():
    """
    Tests behavior with an array smaller than 3 elements.
    """
    array = [1, 2]
    expected = set()
    result = three_sum(array)
    assert result == expected

def test_three_sum_case_with_large_numbers():
    """
    Tests with larger numbers to ensure arithmetic stability (though the logic is O(N^2)).
    """
    array = [-1000, 500, 500, 0, -1000]
    # Sorted: [-1000, -1000, 0, 500, 500]
    # Triplets: (-1000, 0, 1000) - not possible here.
    # (-1000, 500, 500) = 0. This is the only one.