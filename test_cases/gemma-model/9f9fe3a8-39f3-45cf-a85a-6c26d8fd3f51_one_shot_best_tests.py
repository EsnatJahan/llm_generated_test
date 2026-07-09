import pytest
from source_module import binary_search, insertion_sort, merge, tim_sort, main

def test_binary_search_found_in_middle():
    """Test binary_search when the item is found at the middle index."""
    lst = [1, 3, 5, 7, 9]
    # Search for 5 (index 2) in range [0, 4]
    assert binary_search(lst, 5, 0, 4) == 2

def test_binary_search_found_on_left():
    """Test binary_search when the item is found on the left side."""
    lst = [1, 3, 5, 7, 9]
    # Search for 1 (index 0) in range [0, 4]
    assert binary_search(lst, 1, 0, 4) == 0

def test_binary_search_found_on_right():
    """Test binary_search when the item is found on the right side."""
    lst = [1, 3, 5, 7, 9]
    # Search for 9 (index 4) in range [0, 4]
    assert binary_search(lst, 9, 0, 4) == 4

def test_binary_search_item_not_present():
    """Test binary_search when the item is not present (should return index where it would be inserted or boundary)."""
    lst = [1, 3, 5, 7, 9]
    # Search for 4. Should eventually narrow down to an index.
    # Based on implementation, if lst[mid] < item, search right. If lst[mid] > item, search left.
    # For item=4:
    # [1, 3, 5, 7, 9], start=0, end=4, mid=2 (lst[2]=5). 5 > 4, search left [0, 1].
    # [1, 3], start=0, end=1, mid=0 (lst[0]=1). 1 < 4, search right [1, 1].
    # [3], start=1, end=1, mid=1 (lst[1]=3). 3 < 4, search right [2, 1].
    # start > end (2 > 1), returns start=2.
    assert binary_search(lst, 4, 0, 4) == 2

def test_binary_search_single_element():
    """Test binary_search on a list with a single element."""
    lst = [10]
    assert binary_search(lst, 10, 0, 0) == 0
    assert binary_search(lst, 5, 0, 0) == 1 # lst[0] > 5, returns start=0

def test_binary_search_empty_list_edge_case():
    """Test binary_search on an empty list (should likely fail or handle index error if called incorrectly)."""
    # The function assumes lst is non-empty based on start/end logic, but we test boundary conditions.
    # If called with start=0, end=-1, it returns start=0.
    lst = []
    assert binary_search(lst, 5, 0, -1) == 0

def test_insertion_sort_already_sorted():
    """Test insertion_sort on an already sorted list."""
    lst = [1, 2, 3, 4]
    expected = [1, 2, 3, 4]
    assert insertion_sort(lst) == expected

def test_insertion_sort_reverse_sorted():
    """Test insertion_sort on a reverse sorted list."""
    lst = [4, 3, 2, 1]
    expected = [1, 2, 3, 4]
    assert insertion_sort(lst) == expected

def test_insertion_sort_unsorted_list():
    """Test insertion_sort on a general unsorted list."""
    lst = [3, 2, 1]
    expected = [1, 2, 3]
    assert insertion_sort(lst) == expected

def test_insertion_sort_with_duplicates():
    """Test insertion_sort on a list containing duplicate elements."""
    lst = [5, 2, 5, 1]
    expected