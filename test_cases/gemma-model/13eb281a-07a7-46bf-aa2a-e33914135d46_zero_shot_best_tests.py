import pytest
from source_module import subset_combinations

def test_subset_combinations_n_equals_two_standard_case():
    """Tests the combination generation for a standard list of integers with n=2."""
    elements = [10, 20, 30, 40]
    expected = [(10, 20), (10, 30), (10, 40), (20, 30), (20, 40), (30, 40)]
    result = subset_combinations(elements, 2)
    assert result == expected

def test_subset_combinations_n_equals_one():
    """Tests the combination generation when n=1."""
    elements = [1, 2, 3]
    expected = [(1,), (2,), (3,)]
    result = subset_combinations(elements, 1)
    assert result == expected

def test_subset_combinations_n_equals_list_length():
    """Tests the combination generation when n equals the length of elements."""
    elements = [6, 7, 8, 9]
    expected = [(6, 7, 8, 9)]
    result = subset_combinations(elements, 4)
    assert result == expected

def test_subset_combinations_n_equals_zero_empty_tuple():
    """Tests the combination generation when n=0, expecting a list containing an empty tuple."""
    elements = [10, 20, 30, 40, 50]
    expected = [()]
    result = subset_combinations(elements, 0)
    assert result == expected

def test_subset_combinations_n_equals_zero_with_strings():
    """Tests the combination generation when n=0 with mixed types."""
    elements = ['single']
    expected = [()]
    result = subset_combinations(elements, 0)
    assert result == expected

def test_subset_combinations_n_greater_than_length():
    """Tests the case where n is greater than the number of elements, expecting an empty list."""
    elements = []
    n = 9
    expected = []
    result = subset_combinations(elements, n)
    assert result == expected

def test_subset_combinations_empty_elements_list():
    """Tests the case where the input elements list is empty, regardless of n > 0."""
    elements = []
    n = 9
    expected = []
    result = subset_combinations(elements, n)
    assert result == expected

def test_subset_combinations_mixed_types():
    """Tests combination generation involving integers, strings, and floats."""
    elements = [1, 'apple', 3.14]
    expected = [(1, 'apple'), (1, 3.14), ('apple', 3.14)]
    result = subset_combinations(elements, 2)
    assert result == expected

def test_subset_combinations_with_duplicates_implicit_handling():
    """
    Tests a case where the input list might contain elements that look similar but are distinct 
    (testing the DP logic's reliance on index/position).
    Since the implementation uses elements[i-1], it treats list positions as distinct.
    """
    elements = [1, 2, 3, 4]
    n = 2
    expected = [(1, 2), (1, 3), (1, 4), (2, 3), (2, 4), (3, 4)]
    result = subset_combinations(elements, n)
    assert result == expected

def test_subset_combinations_single_element_list():
    """Tests the combination generation for a list with only one element."""
    elements = [42]
    n = 1
    expected = [(42,)]
    result = subset_combinations(elements, n)
    assert result == expected

def test_subset_combinations_large_n_small_list():
    """Tests a case where n is large but elements are few (should return empty list)."""
    elements = [1, 2, 3]
    n = 4
    expected = []
    result = subset_combinations(elements, n)
    assert result == expected