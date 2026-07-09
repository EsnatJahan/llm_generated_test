import pytest
from source_module import binary_search, insertion_sort, merge, tim_sort

def test_binary_search_found_at_mid():
    """Tests binary_search when the item is found at the middle index."""
    lst = [1, 3, 5, 7, 9]
    # Search for 5 (mid index 2)
    result = binary_search(lst, 5, 0, 4)
    assert result == 2

def test_binary_search_found_in_lower_half():
    """Tests binary_search when the item is in the left half."""
    lst = [1, 3, 5, 7, 9]
    # Search for 3 (mid index 2, 5 > 3, search left)
    result = binary_search(lst, 3, 0, 4)
    assert result == 1

def test_binary_search_found_in_upper_half():
    """Tests binary_search when the item is in the right half."""
    lst = [1, 3, 5, 7, 9]
    # Search for 9 (mid index 2, 5 < 9, search right)
    result = binary_search(lst, 9, 0, 4)
    assert result == 4

def test_binary_search_item_not_present():
    """Tests binary_search when the item is not present (should return index where it would be inserted based on logic)."""
    lst = [1, 3, 5, 7, 9]
    # Search for 4 (should end up at index 2, where 5 is)
    # Tracing: mid=2 (5). 5 > 4, search left (0, 1). mid=0 (1). 1 < 4, search right (1, 1). start=end=1. lst[1]=3. 3 < 4. returns start+1 = 2.
    result = binary_search(lst, 4, 0, 4)
    assert result == 2

def test_binary_search_single_element_found():
    """Tests binary_search on a single-element list when found."""
    lst = [10]
    result = binary_search(lst, 10, 0, 0)
    assert result == 0

def test_binary_search_single_element_not_found():
    """Tests binary_search on a single-element list when not found."""
    lst = [10]
    # lst[0] (10) > item (5), returns start (0)
    result = binary_search(lst, 5, 0, 0)
    assert result == 0

def test_binary_search_empty_list_edge_case():
    """Tests binary_search on an empty list (should handle gracefully based on implementation)."""
    lst = []
    # start=0, end=-1. start > end is true. returns start (0)
    result = binary_search(lst, 5, 0, -1)
    assert result == 0

def test_insertion_sort_basic_case():
    """Tests insertion_sort on a simple unsorted list."""
    lst = [3, 2, 1]
    expected = [1, 2, 3]
    assert insertion_sort(lst) == expected

def test_insertion_sort_already_sorted():
    """Tests insertion_sort on an already sorted list."""
    lst = [1, 2, 3, 4]
    expected = [1, 2, 3, 4]
    assert insertion_sort(lst) == expected

def test_insertion_sort_reverse_sorted():
    """Tests insertion_sort on a reverse sorted list."""
    lst = [4, 3, 2, 1]
    expected = [1, 2, 3, 4]
    assert insertion_sort(lst) == expected

def test_insertion_sort_with_duplicates():
    """Tests insertion_sort on a list containing duplicate elements."""
    lst = [5, 2, 5, 1]
    expected = [1, 2, 5, 5]
    assert insertion_sort(lst) == expected

def test_insertion_sort_empty_list():
    """Tests insertion_sort on an empty list."""