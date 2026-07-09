import pytest
from source_module import pigeonhole_sort

def test_pigeonhole_sort_basic_case():
    """Test pigeonhole_sort with a simple, unsorted list of positive integers."""
    arr = [1, 4, 2, 1, 3, 4]
    # Min=1, Max=4, size=4. Holes indexed 0 to 3 correspond to values 1 to 4.
    # Counts: 1: 2, 2: 1, 3: 1, 4: 2
    # Expected sorted result: [1, 1, 2, 3, 4, 4]
    expected = [1, 1, 2, 3, 4, 4]
    result = pigeonhole_sort(arr.copy())  # Use copy as the function modifies in place
    assert result == expected

def test_pigeonhole_sort_already_sorted():
    """Test pigeonhole_sort when the input array is already sorted."""
    arr = [1, 2, 3, 4, 5]
    expected = [1, 2, 3, 4, 5]
    result = pigeonhole_sort(arr.copy())
    assert result == expected

def test_pigeonhole_sort_with_duplicates():
    """Test pigeonhole_sort with a list containing many duplicate elements."""
    arr = [5, 2, 5, 1, 2, 5]
    # Min=1, Max=5, size=5.
    # Counts: 1: 1, 2: 2, 3: 0, 4: 0, 5: 3
    # Expected sorted result: [1, 2, 2, 5, 5, 5]
    expected = [1, 2, 2, 5, 5, 5]
    result = pigeonhole_sort(arr.copy())
    assert result == expected

def test_pigeonhole_sort_with_negative_numbers():
    """Test pigeonhole_sort with a list containing negative numbers."""
    arr = [-3, 1, -1, 3, 0]
    # Min=-3, Max=3, size = 3 - (-3) + 1 = 7.
    # Values relative to Min: -3->0, -1->2, 0->3, 1->4, 3->6
    # Counts: -3: 1, -1: 1, 0: 1, 1: 1, 3: 1
    # Expected sorted result: [-3, -1, 0, 1, 3]
    expected = [-3, -1, 0, 1, 3]
    result = pigeonhole_sort(arr.copy())
    assert result == expected

def test_pigeonhole_sort_single_element():
    """Test pigeonhole_sort with an array containing only one element."""
    arr = [42]
    expected = [42]
    result = pigeonhole_sort(arr.copy())
    assert result == expected

def test_pigeonhole_sort_all_same_elements():
    """Test pigeonhole_sort when all elements in the array are identical."""
    arr = [7, 7, 7, 7]
    expected = [7, 7, 7, 7]
    result = pigeonhole_sort(arr.copy())
    assert result == expected

def test_pigeonhole_sort_empty_array():
    """Test pigeonhole_sort with an empty input array."""
    arr = []
    # max([]) raises ValueError, so we must handle this or ensure the function handles it.
    # Based on the implementation: Max = max(arr) will fail for empty arr.
    # We test the expected failure behavior or assume non-empty input based on typical usage.
    # Since the prompt implies testing the provided code, we test the expected crash if max() is called on empty list.
    with pytest.raises(ValueError):
        pigeonhole_sort(arr)

def test_pigeonhole_sort_with_large_range():
    """Test pigeonhole_sort with a large range of values."""
    arr = [1000, 1, 500, 1000]
    # Min=1, Max=1000, size=1000.