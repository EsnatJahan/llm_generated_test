import pytest
from source_module import comb_sort

def test_comb_sort_example_case():
    """Tests the comb_sort function with the first example provided in the docstring."""
    data = [0, 5, 3, 2, 2]
    expected = [0, 2, 2, 3, 5]
    # Since comb_sort modifies the list in place and returns it, we check the return value
    assert comb_sort(data) == expected

def test_comb_sort_empty_list():
    """Tests the comb_sort function with an empty list."""
    data = []
    expected = []
    assert comb_sort(data) == expected

def test_comb_sort_complex_case():
    """Tests the comb_sort function with a list containing positive, negative, and zero values."""
    data = [99, 45, -7, 8, 2, 0, -15, 3]
    expected = [-15, -7, 0, 2, 3, 8, 45, 99]
    assert comb_sort(data) == expected

def test_comb_sort_already_sorted():
    """Tests the comb_sort function with an already sorted list."""
    data = [1, 2, 3, 4, 5]
    expected = [1, 2, 3, 4, 5]
    assert comb_sort(data) == expected

def test_comb_sort_reverse_sorted():
    """Tests the comb_sort function with a reverse-sorted list."""
    data = [5, 4, 3, 2, 1]
    expected = [1, 2, 3, 4, 5]
    assert comb_sort(data) == expected

def test_comb_sort_with_duplicates():
    """Tests the comb_sort function with a list containing duplicate elements."""
    data = [5, 1, 5, 2, 1]
    expected = [1, 1, 2, 5, 5]
    assert comb_sort(data) == expected

def test_comb_sort_single_element():
    """Tests the comb_sort function with a list containing only one element."""
    data = [42]
    expected = [42]
    assert comb_sort(data) == expected

def test_comb_sort_with_negative_numbers():
    """Tests the comb_sort function with a list containing only negative numbers."""
    data = [-5, -1, -10]
    expected = [-10, -5, -1]
    assert comb_sort(data) == expected

def test_comb_sort_large_random_list():
    """Tests the comb_sort function with a larger, randomly ordered list."""
    import random
    data = [random.randint(0, 1000) for _ in range(20)]
    expected = sorted(data)
    assert comb_sort(data) == expected