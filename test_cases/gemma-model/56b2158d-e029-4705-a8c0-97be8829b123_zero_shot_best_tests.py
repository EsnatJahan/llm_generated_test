import pytest
from source_module import strand_sort

def test_strand_sort_basic_ascending():
    """Tests strand_sort with a standard unsorted list in ascending order."""
    arr = [4, 2, 5, 3, 0, 1]
    expected = [0, 1, 2, 3, 4, 5]
    result = strand_sort(arr)
    assert result == expected

def test_strand_sort_basic_descending():
    """Tests strand_sort with a standard unsorted list in descending order."""
    arr = [4, 2, 5, 3, 0, 1]
    expected = [5, 4, 3, 2, 1, 0]
    result = strand_sort(arr, reverse=True)
    assert result == expected

def test_strand_sort_empty_list():
    """Tests strand_sort with an empty input list."""
    arr = []
    expected = []
    result = strand_sort(arr)
    assert result == expected

def test_strand_sort_already_sorted_ascending():
    """Tests strand_sort with an already sorted list (ascending)."""
    arr = [0, 1, 2, 3, 4, 5]
    expected = [0, 1, 2, 3, 4, 5]
    result = strand_sort(arr)
    assert result == expected

def test_strand_sort_already_sorted_descending():
    """Tests strand_sort with an already sorted list (descending)."""
    arr = [5, 4, 3, 2, 1, 0]
    expected = [5, 4, 3, 2, 1, 0]
    result = strand_sort(arr, reverse=True)
    assert result == expected

def test_strand_sort_with_duplicates():
    """Tests strand_sort with a list containing duplicate elements."""
    arr = [3, 1, 3, 0, 1]
    # Based on logic, the expected result should be sorted according to the operator
    # For ascending (operator.lt), expected is [0, 1, 1, 3, 3]
    expected = [0, 1, 1, 3, 3]
    result = strand_sort(arr)
    assert result == expected

def test_strand_sort_single_element():
    """Tests strand_sort with a list containing only one element."""
    arr = [42]
    expected = [42]
    result = strand_sort(arr)
    assert result == expected

def test_strand_sort_with_negative_numbers():
    """Tests strand_sort with a list containing negative numbers."""
    arr = [-5, -2, -8, -1]
    # Ascending (operator.lt): [-8, -5, -2, -1]
    expected = [-8, -5, -2, -1]
    result = strand_sort(arr)
    assert result == expected

def test_strand_sort_with_mixed_numbers():
    """Tests strand_sort with a mix of positive, negative, and zero."""
    arr = [10, -5, 0, 3]
    # Ascending (operator.lt): [-5, 0, 3, 10]
    expected = [-5, 0, 3, 10]
    result = strand_sort(arr)
    assert result == expected

def test_strand_sort_with_large_numbers():
    """Tests strand_sort with larger integer values."""
    arr = [100, 50, 10]
    expected = [10, 50, 100]
    result = strand_sort(arr)
    assert result == expected

def test_strand_sort_with_reverse_and_duplicates():
    """Tests strand_sort with reverse=True and duplicates."""
    arr = [3, 1, 3, 0, 1]
    # Descending (operator.gt): [3, 3, 1, 1, 0]
    expected = [3, 3, 1, 1, 0]
    result = strand_sort(arr, reverse=True)
    assert result == expected