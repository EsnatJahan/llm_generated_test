import pytest
from source_module import *

def test_merge_sort_example_case():
    """Tests merge_sort with a standard list containing mixed positive and negative numbers."""
    collection = [0, 5, 3, 2, 2]
    expected = [0, 2, 2, 3, 5]
    assert merge_sort(collection) == expected

def test_merge_sort_empty_list():
    """Tests merge_sort with an empty list, which should return an empty list."""
    collection = []
    expected = []
    assert merge_sort(collection) == expected

def test_merge_sort_list_with_negatives():
    """Tests merge_sort with a list containing negative numbers."""
    collection = [-2, -5, -45]
    expected = [-45, -5, -2]
    assert merge_sort(collection) == expected

def test_merge_sort_already_sorted_list():
    """Tests merge_sort with a list that is already sorted."""
    collection = [1, 2, 3, 4, 5]
    expected = [1, 2, 3, 4, 5]
    assert merge_sort(collection) == expected

def test_merge_sort_list_with_duplicates():
    """Tests merge_sort with a list containing duplicate elements."""
    collection = [4, 2, 4, 1, 2]
    expected = [1, 2, 2, 4, 4]
    assert merge_sort(collection) == expected

def test_merge_sort_single_element_list():
    """Tests merge_sort with a list containing only one element."""
    collection = [42]
    expected = [42]
    assert merge_sort(collection) == expected

def test_merge_sort_list_with_all_same_elements():
    """Tests merge_sort with a list where all elements are identical."""
    collection = [7, 7, 7, 7]
    expected = [7, 7, 7, 7]
    assert merge_sort(collection) == expected

def test_merge_sort_list_with_negative_and_positive():
    """Tests merge_sort with a mix of negative and positive integers."""
    collection = [-10, 5, 0, -3]
    expected = [-10, -3, 0, 5]
    assert merge_sort(collection) == expected

def test_merge_sort_large_random_list():
    """Tests merge_sort with a larger, randomly generated list."""
    import random
    data = [random.randint(-100, 100) for _ in range(20)]
    
    # Create a sorted version for comparison
    expected = sorted(data)
    
    result = merge_sort(data)
    assert result == expected

def test_merge_sort_list_with_floats():
    """Tests merge_sort with a list containing floating-point numbers."""
    collection = [3.14, 1.0, 2.71, 0.5]
    expected = [0.5, 1.0, 2.71, 3.14]
    assert merge_sort(collection) == expected

def test_merge_sort_list_with_mixed_types_if_comparable():
    """Tests merge_sort with a list containing integers and floats (if Python allows comparison)."""
    collection = [5, 1.5, 2, 0.5]
    expected = [0.5, 1.5, 2, 5]
    assert merge_sort(collection) == expected