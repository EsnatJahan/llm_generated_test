import pytest
from source_module import heaps

def test_heaps_empty_list():
    """Tests the heaps function with an empty list, expecting [()]."""
    expected = [()]
    assert heaps([]) == expected

def test_heaps_single_element():
    """Tests the heaps function with a single-element list, expecting [(element,)]."""
    arr = [0]
    expected = [(0,)]
    assert heaps(arr) == expected

def test_heaps_two_elements_with_negatives():
    """Tests the heaps function with a list containing negative and positive numbers."""
    arr = [-1, 1]
    # The order might vary based on the specific implementation details, 
    # but we check if the set of permutations matches the expected set.
    result = heaps(arr)
    expected_set = {(-1, 1), (1, -1)}
    assert set(result) == expected_set

def test_heaps_three_elements():
    """Tests the heaps function with a list of three distinct elements."""
    arr = [1, 2, 3]
    expected = [
        (1, 2, 3), (2, 1, 3), (3, 1, 2), 
        (1, 3, 2), (2, 3, 1), (3, 2, 1)
    ]
    assert heaps(arr) == expected

def test_heaps_list_with_duplicates():
    """Tests the heaps function with a list containing duplicate elements."""
    arr = [1, 1, 2]
    # Expected permutations: (1, 1, 2), (1, 2, 1), (1, 1, 2) [duplicate], (1, 2, 1) [duplicate], (2, 1, 1), (1, 1, 2) [duplicate]
    # The algorithm generates permutations based on indices, so we expect unique permutations if the input list is treated as distinct items initially, 
    # but Heap's algorithm generates all positional swaps.
    # For [1, 1, 2], the unique permutations are (1, 1, 2), (1, 2, 1), (2, 1, 1).
    result = heaps(arr)
    expected_set = {(1, 1, 2), (1, 2, 1), (2, 1, 1)}
    assert set(result) == expected_set

def test_heaps_list_with_zeros():
    """Tests the heaps function with a list containing zero."""
    arr = [0, 1]
    expected_set = {(0, 1), (1, 0)}
    result = heaps(arr)
    assert set(result) == expected_set

def test_heaps_list_with_negative_and_zero():
    """Tests the heaps function with a list containing negative numbers and zero."""
    arr = [-1, 0]
    expected_set = {(-1, 0), (0, -1)}
    result = heaps(arr)
    assert set(result) == expected_set

def test_heaps_length_four():
    """Tests the heaps function with a list of length four to check general functionality."""
    arr = [1, 2, 3, 4]
    result = heaps(arr)
    
    # Check size: 4! = 24 permutations
    assert len(result) == 24
    
    # Check if all elements in the result are tuples of length 4
    for p in result:
        assert isinstance(p, tuple)
        assert len(p) == 4