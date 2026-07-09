import pytest
from source_module import pancake_sort

def test_pancake_sort_example_case():
    """Tests the pancake_sort function with the example case provided in the docstring."""
    arr = [0, 5, 3, 2, 2]
    expected = [0, 2, 2, 3, 5]
    assert pancake_sort(arr) == expected

def test_pancake_sort_empty_list():
    """Tests the pancake_sort function with an empty list."""
    arr = []
    expected = []
    assert pancake_sort(arr) == expected

def test_pancake_sort_negative_numbers():
    """Tests the pancake_sort function with an array containing negative numbers."""
    arr = [-2, -5, -45]
    expected = [-45, -5, -2]
    assert pancake_sort(arr) == expected

def test_pancake_sort_already_sorted():
    """Tests the pancake_sort function with an already sorted array."""
    arr = [1, 2, 3, 4, 5]
    expected = [1, 2, 3, 4, 5]
    assert pancake_sort(arr) == expected

def test_pancake_sort_reverse_sorted():
    """Tests the pancake_sort function with a reverse sorted array."""
    arr = [5, 4, 3, 2, 1]
    # Manual trace/verification for reverse sorted array:
    # Initial: [5, 4, 3, 2, 1], cur=5
    # 1. Max is 5 at index 0. Reverse [5] -> [5] + [4, 3, 2, 1] = [5, 4, 3, 2, 1] (No change if mi=0)
    #    Reverse whole list: [1, 2, 3, 4, 5]
    #    cur=4
    # 2. Max in [1, 2, 3, 4] is 4 at index 3. Reverse [1, 2, 3, 4] up to index 3: [4, 3, 2, 1] + [] = [4, 3, 2, 1]
    #    Reverse whole list: [1, 2, 3, 4] + [5] = [1, 2, 3, 4, 5]
    #    cur=3
    # ... eventually sorts to [1, 2, 3, 4, 5]
    expected = [1, 2, 3, 4, 5]
    assert pancake_sort(arr) == expected

def test_pancake_sort_with_duplicates():
    """Tests the pancake_sort function with an array containing duplicate elements."""
    arr = [3, 1, 3, 2, 1]
    expected = [1, 1, 2, 3, 3]
    assert pancake_sort(arr) == expected

def test_pancake_sort_single_element():
    """Tests the pancake_sort function with a single-element array."""
    arr = [42]
    expected = [42]
    assert pancake_sort(arr) == expected

def test_pancake_sort_with_large_numbers():
    """Tests the pancake_sort function with larger, distinct numbers."""
    arr = [10, 50, 20, 40, 30]
    expected = [10, 20, 30, 40, 50]
    assert pancake_sort(arr) == expected