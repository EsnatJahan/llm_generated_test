import pytest
from source_module import comb_sort

def test_comb_sort_example_case_1():
    """Tests comb_sort with the first example case from the docstring."""
    data = [0, 5, 3, 2, 2]
    expected = [0, 2, 2, 3, 5]
    result = comb_sort(data)
    assert result == expected

def test_comb_sort_empty_list():
    """Tests comb_sort with an empty list."""
    data = []
    expected = []
    result = comb_sort(data)
    assert result == expected

def test_comb_sort_complex_case():
    """Tests comb_sort with a list containing positive, negative, and zero values."""
    data = [99, 45, -7, 8, 2, 0, -15, 3]
    expected = [-15, -7, 0, 2, 3, 8, 45, 99]
    result = comb_sort(data)
    assert result == expected

def test_comb_sort_already_sorted():
    """Tests comb_sort with an already sorted list."""
    data = [1, 2, 3, 4, 5]
    expected = [1, 2, 3, 4, 5]
    result = comb_sort(data)
    assert result == expected

def test_comb_sort_reverse_sorted():
    """Tests comb_sort with a reverse sorted list."""
    data = [5, 4, 3, 2, 1]
    expected = [1, 2, 3, 4, 5]
    result = comb_sort(data)
    assert result == expected

def test_comb_sort_with_duplicates():
    """Tests comb_sort with a list containing duplicate elements."""
    data = [5, 1, 5, 2, 1]
    expected = [1, 1, 2, 5, 5]
    result = comb_sort(data)
    assert result == expected

def test_comb_sort_single_element():
    """Tests comb_sort with a list containing only one element."""
    data = [42]
    expected = [42]
    result = comb_sort(data)
    assert result == expected

def test_comb_sort_with_negative_numbers():
    """Tests comb_sort with a list containing only negative numbers."""
    data = [-5, -1, -10, -3]
    expected = [-10, -5, -3, -1]
    result = comb_sort(data)
    assert result == expected

def test_comb_sort_large_random_list():
    """Tests comb_sort with a larger, randomly ordered list."""
    import random
    data = [random.randint(0, 100) for _ in range(15)]
    expected = sorted(data)
    result = comb_sort(data)
    assert result == expected