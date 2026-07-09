import pytest
from source_module import permute, permute_iter, permute_recursive

def test_permute_simple_case():
    """Tests the permutation of a list with three distinct elements."""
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
    assert sorted(result) == sorted(expected_permutations)
    assert len(result) == 6

def test_permute_single_element():
    """Tests permutation of a list with a single element."""
    elements = [5]
    expected = [[5]]
    result = permute(elements)
    assert result == expected

def test_permute_empty_list():
    """Tests permutation of an empty list."""
    elements = []
    expected = [[]]
    result = permute(elements)
    assert result == expected

def test_permute_two_elements():
    """Tests permutation of a list with two distinct elements."""
    elements = [1, 2]
    expected = [[1, 2], [2, 1]]
    result = permute(elements)
    assert sorted(result) == sorted(expected)
    assert len(result) == 2

def test_permute_with_duplicates_behavior():
    """
    Tests permutation behavior when input contains duplicates.
    Note: The provided implementation assumes distinct elements based on the example,
    but we test how the recursive logic handles it.
    """
    elements = [1, 1, 2]
    # Expected permutations for [1, 1, 2] are: [1, 1, 2], [1, 2, 1], [1, 1, 2] (duplicate), [1, 2, 1], [2, 1, 1], [1, 2, 1]
    # The provided implementation generates permutations based on indices, which might produce duplicates if elements are not distinct.
    # We rely on the implementation's logic for this test.
    result = permute(elements)
    # For [1, 1, 2]:
    # permute([1, 2]) -> [[1, 2], [2, 1]]
    # Element 1 is '1'.
    # From [1, 2]: [1] + [1] + [2] -> [1, 1, 2]
    # From [2, 1]: [2] + [1] + [1] -> [2, 1, 1]
    # This implementation will generate duplicates if input has duplicates.
    assert len(result) == 6 # 3! = 6, even with duplicates, the structure generates 6 paths based on indices.

def test_permute_iter_simple_case():
    """Tests the iterator version of permute for a simple case."""
    elements = [1, 2, 3]
    iter_permute = permute_iter(elements)
    
    result_list = list(iter_permute)
    expected_permutations = [
        [1, 2, 3],
        [1, 3, 2],
        [2, 1, 3],
        [2, 3, 1],
        [3, 1, 2],
        [3, 2, 1]
    ]
    assert sorted(result_list) == sorted(expected_permutations)
    assert len(result_list) == 6

def test_permute_iter_single_element():
    """Tests the iterator version of permute for a single element."""
    elements = [42]
    iter_permute = permute_iter(elements)
    result_list = list(iter_permute)
    assert result_list == [[42]]

def test_permute_iter_empty_list():
    """Tests the iterator version of permute for an empty list."""
    elements = []
    iter_permute = permute_iter(elements)
    result_list = list(iter_permute)
    assert result_list == [[]]