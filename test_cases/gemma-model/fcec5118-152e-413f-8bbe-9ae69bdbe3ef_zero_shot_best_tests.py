import pytest
from source_module import quick_sort

def test_quick_sort_empty_list():
    """Test quick_sort with an empty list."""
    data = []
    expected = []
    assert quick_sort(data) == expected

def test_quick_sort_single_element():
    """Test quick_sort with a list containing a single element."""
    data = [5]
    expected = [5]
    assert quick_sort(data) == expected

def test_quick_sort_already_sorted_list():
    """Test quick_sort with an already sorted list of integers."""
    data = [1, 2, 3, 4, 5]
    expected = [1, 2, 3, 4, 5]
    assert quick_sort(data) == expected

def test_quick_sort_reverse_sorted_list():
    """Test quick_sort with a reverse sorted list of integers."""
    data = [5, 4, 3, 2, 1]
    expected = [1, 2, 3, 4, 5]
    assert quick_sort(data) == expected

def test_quick_sort_list_with_duplicates():
    """Test quick_sort with a list containing duplicate elements."""
    data = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3]
    expected = sorted(data)
    assert quick_sort(data) == expected

def test_quick_sort_list_with_negative_numbers():
    """Test quick_sort with a list containing negative numbers."""
    data = [-5, 0, 3, -1, 2]
    expected = sorted(data)
    assert quick_sort(data) == expected

def test_quick_sort_list_with_floats():
    """Test quick_sort with a list containing floating-point numbers."""
    data = [2.2, 1.1, 0.0, 3.3]
    expected = sorted(data)
    assert quick_sort(data) == expected

def test_quick_sort_from_doctest_case_integers():
    """Test quick_sort using the case provided in the doctest ([2, 1, 0])."""
    data = [2, 1, 0]
    expected = [0, 1, 2]
    assert quick_sort(data) == expected

def test_quick_sort_from_doctest_case_floats():
    """Test quick_sort using the case provided in the doctest ([2.2, 1.1, 0])."""
    data = [2.2, 1.1, 0]
    expected = [0, 1.1, 2.2]
    assert quick_sort(data) == expected