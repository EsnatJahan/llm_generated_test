import pytest
from source_module import heaps

def test_heaps_empty_list():
    """Test heaps algorithm with an empty list."""
    expected = [()]
    assert heaps([]) == expected

def test_heaps_single_element():
    """Test heaps algorithm with a single-element list."""
    expected = [(0,)]
    assert heaps([0]) == expected

def test_heaps_two_elements_with_negatives():
    """Test heaps algorithm with a list containing negative and positive numbers."""
    # The order might depend on the implementation details, but we check for set equality of permutations
    result = heaps([-1, 1])
    expected = [(-1, 1), (1, -1)]
    assert sorted(result) == sorted(expected)

def test_heaps_three_elements():
    """Test heaps algorithm with a list of three distinct elements."""
    arr = [1, 2, 3]
    result = heaps(arr)
    expected = [(1, 2, 3), (2, 1, 3), (3, 1, 2), (1, 3, 2), (2, 3, 1), (3, 2, 1)]
    assert sorted(result) == sorted(expected)

def test_heaps_list_with_duplicates():
    """Test heaps algorithm with a list containing duplicate elements (though not explicitly in doctests, good robustness check)."""
    arr = [1, 1, 2]
    result = heaps(arr)
    # Expected permutations of [1, 1, 2] are: (1, 1, 2), (1, 2, 1), (1, 1, 2) [duplicate], (1, 2, 1) [duplicate], (2, 1, 1), (2, 1, 1) [duplicate]
    # Heap's algorithm generates all permutations based on index swaps, resulting in duplicates if elements are identical.
    # The number of unique permutations is 3! / 2! = 3. Heap's algorithm generates N! results.
    # For [1, 1, 2], N=3, so 6 results are expected.
    expected_count = 6
    assert len(result) == expected_count
    
    # Check if all generated tuples are valid permutations of [1, 1, 2]
    valid_permutations = {
        (1, 1, 2), (1, 2, 1), (2, 1, 1)
    }
    for p in result:
        assert p in valid_permutations

def test_heaps_list_with_zeros():
    """Test heaps algorithm with a list containing zero."""
    arr = [0, 1]
    result = heaps(arr)
    expected = [(0, 1), (1, 0)]
    assert sorted(result) == sorted(expected)

def test_heaps_list_with_negative_and_zero():
    """Test heaps algorithm with a list containing negative numbers and zero."""
    arr = [-1, 0]
    result = heaps(arr)
    expected = [(-1, 0), (0, -1)]
    assert sorted(result) == sorted(expected)