import pytest
from source_module import heaps

def test_heaps_empty_list():
    """Test heaps algorithm with an empty list."""
    expected = [()]
    assert heaps([]) == expected

def test_heaps_single_element():
    """Test heaps algorithm with a single-element list."""
    arr = [0]
    expected = [(0,)]
    assert heaps(arr) == expected

def test_heaps_two_elements_with_negative():
    """Test heaps algorithm with two elements, one positive and one negative."""
    arr = [-1, 1]
    # The order might depend on the implementation details, but we check for set equality of permutations
    # The doctest specifies [(-1, 1), (1, -1)]
    expected = [(-1, 1), (1, -1)]
    assert heaps(arr) == expected

def test_heaps_three_elements():
    """Test heaps algorithm with a list of three distinct elements."""
    arr = [1, 2, 3]
    expected = [
        (1, 2, 3), (2, 1, 3), (3, 1, 2),
        (1, 3, 2), (2, 3, 1), (3, 2, 1)
    ]
    assert heaps(arr) == expected

def test_heaps_list_with_duplicates():
    """Test heaps algorithm with a list containing duplicate elements (inferred behavior)."""
    # Since the implementation swaps elements, duplicates might lead to duplicate permutations
    # if the input list is treated as distinct indices initially.
    # Let's test [1, 1, 2]
    arr = [1, 1, 2]
    result = heaps(arr)
    
    # Expected permutations of [1, 1, 2] are: (1, 1, 2), (1, 2, 1), (1, 1, 2) [duplicate], (1, 2, 1), (2, 1, 1), (1, 2, 1) [duplicate]
    # The standard permutation count for [1, 1, 2] is 3! / 2! = 3 unique permutations.
    # Heap's algorithm generates all N! permutations, even if elements are identical.
    
    # We rely on the implementation logic to determine the exact output for duplicates.
    # For N=3, it should generate 6 results.
    assert len(result) == 6
    
    # Check if all generated tuples are valid permutations of [1, 1, 2]
    valid_permutations = {
        (1, 1, 2), (1, 2, 1), (2, 1, 1)
    }
    for p in result:
        assert p in valid_permutations

def test_heaps_list_with_zeros():
    """Test heaps algorithm with a list containing zero."""
    arr = [0, 1]
    expected = [(0, 1), (1, 0)]
    assert heaps(arr) == expected

def test_heaps_list_with_negative_and_zero():
    """Test heaps algorithm with a list containing negative numbers and zero."""
    arr = [-1, 0]
    expected = [(-1, 0), (0, -1)]
    assert heaps(arr) == expected

def test_heaps_list_with_larger_numbers():
    """Test heaps algorithm with a list of larger distinct numbers."""
    arr = [5, 10, 15]
    result = heaps(arr)
    assert len(result) == 6
    
    # Check if all generated tuples are valid permutations of [5, 10, 15]
    valid_elements = {5, 10, 15}
    for p in result:
        assert set(p) == valid_elements