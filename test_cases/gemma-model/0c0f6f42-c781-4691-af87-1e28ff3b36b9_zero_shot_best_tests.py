import pytest
from source_module import pigeonhole_sort

def test_pigeonhole_sort_basic_case():
    """Test pigeonhole_sort with a simple, unsorted list of positive integers."""
    arr = [1, 4, 2, 1, 3]
    # Min = 1, Max = 4, size = 4 - 1 + 1 = 4
    # Holes indices: 0 (value 1), 1 (value 2), 2 (value 3), 3 (value 4)
    # Counts: 1: 2, 2: 1, 3: 1, 4: 1
    # Expected sorted array: [1, 1, 2, 3, 4]
    expected = [1, 1, 2, 3, 4]
    result = pigeonhole_sort(arr.copy())  # Use copy as the function modifies in-place
    assert result == expected

def test_pigeonhole_sort_already_sorted():
    """Test pigeonhole_sort with an already sorted list."""
    arr = [1, 2, 3, 4, 5]
    expected = [1, 2, 3, 4, 5]
    result = pigeonhole_sort(arr.copy())
    assert result == expected

def test_pigeonhole_sort_reverse_sorted():
    """Test pigeonhole_sort with a reverse sorted list."""
    arr = [5, 4, 3, 2, 1]
    expected = [1, 2, 3, 4, 5]
    result = pigeonhole_sort(arr.copy())
    assert result == expected

def test_pigeonhole_sort_with_duplicates():
    """Test pigeonhole_sort with a list containing duplicate elements."""
    arr = [3, 1, 3, 2, 1, 2]
    # Min = 1, Max = 3, size = 3
    # Holes indices: 0 (value 1), 1 (value 2), 2 (value 3)
    # Counts: 1: 2, 2: 2, 3: 2
    # Expected sorted array: [1, 1, 2, 2, 3, 3]
    expected = [1, 1, 2, 2, 3, 3]
    result = pigeonhole_sort(arr.copy())
    assert result == expected

def test_pigeonhole_sort_with_negative_numbers():
    """Test pigeonhole_sort with a list containing negative numbers."""
    arr = [-3, 1, -1, 3, 0]
    # Min = -3, Max = 3, size = 3 - (-3) + 1 = 7
    # Values: -3, -1, 0, 1, 3
    # Indices (value - Min): 0, 2, 3, 4, 6
    # Counts: -3: 1, -1: 1, 0: 1, 1: 1, 3: 1
    # Expected sorted array: [-3, -1, 0, 1, 3]
    expected = [-3, -1, 0, 1, 3]
    result = pigeonhole_sort(arr.copy())
    assert result == expected

def test_pigeonhole_sort_with_large_range():
    """Test pigeonhole_sort with a list having a large range of values."""
    arr = [10, 1, 5, 8]
    # Min = 1, Max = 10, size = 10
    # Expected sorted array: [1, 5, 8, 10]
    expected = [1, 5, 8, 10]
    result = pigeonhole_sort(arr.copy())
    assert result == expected

def test_pigeonhole_sort_single_element():
    """Test pigeonhole_sort with a list containing only one element."""
    arr = [42]
    expected = [42]
    result = pigeonhole_sort(arr.copy())
    assert result == expected

def test_pigeonhole_sort_empty_list():
    """Test pigeonhole_sort with an empty list."""
    arr = []
    expected = []