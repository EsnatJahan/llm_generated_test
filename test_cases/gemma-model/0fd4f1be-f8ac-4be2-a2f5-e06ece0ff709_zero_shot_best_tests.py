import pytest
from source_module import permute, permute_iter, permute_recursive

def test_permute_basic_case():
    """Tests the permute function with a simple list of three distinct elements."""
    elements = [1, 2, 3]
    expected_permutations = [
        [1, 2, 3],
        [1, 3, 2],
        [2, 1, 3],
        [2, 3, 1],
        [3, 1, 2],
        [3, 2, 1]
    ]
    result = permute(elements)
    # Since the order of permutations returned by permute is not strictly defined
    # by the recursive structure, we check if the set of results matches the expected set.
    assert sorted(result) == sorted(expected_permutations)
    assert len(result) == len(expected_permutations)

def test_permute_single_element():
    """Tests the permute function with a list containing a single element."""
    elements = [5]
    expected = [[5]]
    result = permute(elements)
    assert result == expected

def test_permute_empty_list():
    """Tests the permute function with an empty list."""
    elements = []
    expected = [[]]
    result = permute(elements)
    assert result == expected

def test_permute_two_elements():
    """Tests the permute function with a list of two distinct elements."""
    elements = [1, 2]
    expected = [[1, 2], [2, 1]]
    result = permute(elements)
    assert sorted(result) == sorted(expected)
    assert len(result) == 2

def test_permute_with_duplicates_assumption_check():
    """
    Tests permute with elements that are not distinct, although the docstring
    implies distinct numbers. The implementation handles duplicates by generating
    permutations based on index swapping.
    """
    elements = [1, 1, 2]
    # Expected permutations for [1a, 1b, 2]:
    # [1, 1, 2], [1, 2, 1], [1, 1, 2] (duplicate), [1, 2, 1], [2, 1, 1], [1, 1, 2] (duplicate)
    # The implementation generates permutations based on swapping elements at index i.
    # Let's trace the expected output based on the provided recursive logic:
    # elements[0] = 1
    # permute([1, 2]): [[1, 2], [2, 1]]
    # 1. perm = [1, 2]
    #    i=0: [] + [1] + [1, 2] -> [1, 1, 2]
    #    i=1: [1] + [1] + [2] -> [1, 1, 2]
    #    i=2: [1, 2] + [1] + [] -> [1, 2, 1]
    # 2. perm = [2, 1]
    #    i=0: [] + [1] + [2, 1] -> [1, 2, 1]
    #    i=1: [2] + [1] + [1] -> [2, 1, 1]
    #    i=2: [2, 1] + [1] + [] -> [2, 1, 1]
    expected_set = {
        [1, 1, 2],
        [1, 2, 1],
        [2, 1, 1]
    }
    result = permute(elements)
    assert set(result) == expected_set
    assert len(result) == 3

def test_permute_iter_basic_case():
    """Tests the permute_iter function with a simple list of three distinct elements."""
    elements = [1, 2, 3]
    # We convert the iterator to a list to check all yielded values
    result = list(permute_iter(elements))