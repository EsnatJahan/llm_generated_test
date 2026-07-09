import pytest
from source_module import merge_sort

def test_merge_sort_example_case_heterogeneous():
    """Tests merge_sort with a standard list containing heterogeneous comparable items."""
    collection = [0, 5, 3, 2, 2]
    expected = [0, 2, 2, 3, 5]
    assert merge_sort(collection) == expected

def test_merge_sort_empty_list():
    """Tests merge_sort with an empty list."""
    collection = []
    expected = []
    assert merge_sort(collection) == expected

def test_merge_sort_negative_numbers():
    """Tests merge_sort with a list containing negative numbers."""
    collection = [-2, -5, -45]
    expected = [-45, -5, -2]
    assert merge_sort(collection) == expected

def test_merge_sort_already_sorted():
    """Tests merge_sort with an already sorted list."""
    collection = [1, 2, 3, 4, 5]
    # Based on the implementation logic, this will result in a specific structure.
    # min/max will pick 1 and 5, then 2 and 4, then 3.
    # start: [1, 2, 3]
    # end: [5, 4] -> reversed: [4, 5]
    # collection remaining: []
    # Result: [1, 2, 3] + [] + [4, 5] = [1, 2, 3, 4, 5]
    expected = [1, 2, 3, 4, 5]
    assert merge_sort(collection) == expected

def test_merge_sort_reverse_sorted():
    """Tests merge_sort with a reverse sorted list."""
    collection = [5, 4, 3, 2, 1]
    # min/max will pick 1 and 5, then 2 and 4, then 3.
    # start: [1, 2, 3]
    # end: [5, 4] -> reversed: [4, 5]
    # collection remaining: []
    # Result: [1, 2, 3] + [] + [4, 5] = [1, 2, 3, 4, 5]
    expected = [1, 2, 3, 4, 5]
    assert merge_sort(collection) == expected

def test_merge_sort_with_duplicates():
    """Tests merge_sort with a list containing duplicate elements."""
    collection = [1, 3, 1, 3]
    # Iteration 1: min=1, max=3. start=[1], end=[3]. collection=[3, 1]
    # Iteration 2: min=1, max=3. start=[1, 1], end=[3, 3]. collection=[]
    # end.reverse() -> [3, 3]
    # Result: [1, 1] + [] + [3, 3] = [1, 1, 3, 3]
    expected = [1, 1, 3, 3]
    assert merge_sort(collection) == expected

def test_merge_sort_single_element():
    """Tests merge_sort with a list containing only one element."""
    collection = [42]
    # The while loop condition (len(collection) > 1) is false immediately.
    # start=[], end=[]
    # collection remains [42]
    # end.reverse() -> []
    # Result: [] + [42] + [] = [42]
    expected = [42]
    assert merge_sort(collection) == expected