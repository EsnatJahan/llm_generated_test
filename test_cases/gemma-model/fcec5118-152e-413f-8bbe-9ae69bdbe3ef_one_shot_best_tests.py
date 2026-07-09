import pytest
from source_module import quick_sort

def test_quick_sort_already_sorted_list():
    """Test quick_sort with an already sorted list."""
    data = [1, 2, 3, 4, 5]
    expected = [1, 2, 3, 4, 5]
    assert quick_sort(data) == expected

def test_quick_sort_reverse_sorted_list():
    """Test quick_sort with a reverse sorted list."""
    data = [5, 4, 3, 2, 1]
    expected = [1, 2, 3, 4, 5]
    assert quick_sort(data) == expected

def test_quick_sort_with_duplicates():
    """Test quick_sort with a list containing duplicate elements."""
    data = [3, 1, 3, 2, 1]
    expected = [1, 1, 2, 3, 3]
    assert quick_sort(data) == expected

def test_quick_sort_with_negative_numbers():
    """Test quick_sort with a list containing negative numbers."""
    data = [-5, 0, 3, -10, 1]
    expected = [-10, -5, 0, 1, 3]
    assert quick_sort(data) == expected

def test_quick_sort_empty_list():
    """Test quick_sort with an empty list (edge case)."""
    data = []
    expected = []
    assert quick_sort(data) == expected

def test_quick_sort_single_element_list():
    """Test quick_sort with a list containing a single element (edge case)."""
    data = [42]
    expected = [42]
    assert quick_sort(data) == expected

def test_quick_sort_from_doctests_integers():
    """Test quick_sort using integer lists as specified in doctests."""
    data = [2, 1, 0]
    expected = sorted(data)
    assert quick_sort(data) == expected

def test_quick_sort_from_doctests_floats():
    """Test quick_sort using float lists as specified in doctests."""
    data = [2.2, 1.1, 0]
    expected = sorted(data)
    assert quick_sort(data) == expected

def test_quick_sort_from_doctests_string():
    """Test quick_sort using a string as specified in doctests."""
    data = "quick_sort"
    expected = sorted(list(data))
    # Note: The doctest implies quick_sort("quick_sort") == sorted("quick_sort")
    # sorted("quick_sort") results in ['_', 'c', 'i', 'k', 'o', 'q', 'r', 's', 't']
    # Let's verify the expected behavior based on the doctest:
    # sorted("quick_sort") -> ['_', 'c', 'i', 'k', 'o', 'q', 'r', 's', 't']
    assert quick_sort(data) == sorted(list(data))