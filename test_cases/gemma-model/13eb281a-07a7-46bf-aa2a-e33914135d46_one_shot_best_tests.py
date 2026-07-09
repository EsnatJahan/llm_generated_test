import pytest
from source_module import subset_combinations

def test_subset_combinations_standard_case_n_equals_2():
    """Tests the combination calculation for a standard list with n=2."""
    elements = [10, 20, 30, 40]
    expected = [(10, 20), (10, 30), (10, 40), (20, 30), (20, 40), (30, 40)]
    result = subset_combinations(elements, 2)
    assert result == expected

def test_subset_combinations_n_equals_1():
    """Tests the combination calculation when n=1."""
    elements = [1, 2, 3]
    expected = [(1,), (2,), (3,)]
    result = subset_combinations(elements, 1)
    assert result == expected

def test_subset_combinations_n_equals_list_length():
    """Tests the combination calculation when n equals the length of elements."""
    elements = [6, 7, 8, 9]
    expected = [(6, 7, 8, 9)]
    result = subset_combinations(elements, 4)
    assert result == expected

def test_subset_combinations_n_equals_zero():
    """Tests the combination calculation when n=0, expecting a list containing an empty tuple."""
    elements = [10, 20, 30, 40, 50]
    expected = [()]
    result = subset_combinations(elements, 0)
    assert result == expected

def test_subset_combinations_single_element_list_n_equals_one():
    """Tests combination calculation for a single-element list with n=1."""
    elements = [42]
    expected = [(42,)]
    result = subset_combinations(elements, 1)
    assert result == expected

def test_subset_combinations_with_mixed_types():
    """Tests combination calculation involving mixed types (int, str, float)."""
    elements = [1, 'apple', 3.14]
    expected = [(1, 'apple'), (1, 3.14), ('apple', 3.14)]
    result = subset_combinations(elements, 2)
    assert result == expected

def test_subset_combinations_n_equals_three():
    """Tests the combination calculation when n equals the length of elements (n=3)."""
    elements = [1, 2, 3]
    expected = [(1, 2, 3)]
    result = subset_combinations(elements, 3)
    assert result == expected

def test_subset_combinations_empty_elements_list():
    """Tests the case where the input elements list is empty."""
    elements = []
    n = 9
    expected = []
    result = subset_combinations(elements, n)
    assert result == expected

def test_subset_combinations_n_greater_than_list_length():
    """Tests the case where n is greater than the number of elements."""
    elements = [1, 2, 3]
    n = 4
    expected = []
    result = subset_combinations(elements, n)
    assert result == expected

def test_subset_combinations_empty_list_n_zero():
    """Tests the case where elements list is empty and n=0."""
    elements = []
    n = 0
    expected = [()]
    result = subset_combinations(elements, n)
    assert result == expected

def test_subset_combinations_single_element_list_n_equals_zero():
    """Tests the case where the input list has one element and n=0."""
    elements = ['single']
    n = 0
    expected = [()]
    result = subset_combinations(elements, n)
    assert result == expected

def test_subset_combinations_with_duplicates_if_allowed_by_logic():
    """
    Tests a case where elements might be conceptually distinct but the DP logic handles it.
    Note: The provided implementation seems to treat elements by index, so duplicates in input
    will be treated as distinct elements based on their position.
    """
    elements = [1, 1, 2]
    n = 2
    # Expected combinations based on indices: (1_idx0, 1_idx1), (1_idx0,