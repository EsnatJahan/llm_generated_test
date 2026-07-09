import pytest
from source_module import merge_sort, merge

def test_merge_sort_empty_list():
    """Test merge_sort with an empty list."""
    arr = []
    expected = []
    result = merge_sort(arr)
    assert result == expected

def test_merge_sort_single_element():
    """Test merge_sort with a list containing a single element."""
    arr = [5]
    expected = [5]
    result = merge_sort(arr)
    assert result == expected

def test_merge_sort_already_sorted_list():
    """Test merge_sort with an already sorted list."""
    arr = [1, 2, 3, 4, 5]
    expected = [1, 2, 3, 4, 5]
    result = merge_sort(arr)
    assert result == expected

def test_merge_sort_reverse_sorted_list():
    """Test merge_sort with a reverse sorted list."""
    arr = [5, 4, 3, 2, 1]
    expected = [1, 2, 3, 4, 5]
    result = merge_sort(arr)
    assert result == expected

def test_merge_sort_unsorted_list():
    """Test merge_sort with a general unsorted list."""
    arr = [3, 1, 4, 1, 5, 9, 2, 6]
    expected = [1, 1, 2, 3, 4, 5, 6, 9]
    result = merge_sort(arr)
    assert result == expected

def test_merge_sort_list_with_duplicates():
    """Test merge_sort with a list containing duplicate elements."""
    arr = [4, 2, 4, 1, 2, 1]
    expected = [1, 1, 2, 2, 4, 4]
    result = merge_sort(arr)
    assert result == expected

def test_merge_sort_list_with_negative_numbers():
    """Test merge_sort with a list containing negative numbers."""
    arr = [-5, 2, -1, 0, 4]
    expected = [-5, -1, 0, 2, 4]
    result = merge_sort(arr)
    assert result == expected

def test_merge_sort_list_with_mixed_types_if_sortable():
    """Test merge_sort with a list of integers (assuming standard comparison)."""
    # Although the function handles any comparable elements, we stick to integers for deterministic testing
    arr = [3, 1, 2]
    expected = [1, 2, 3]
    result = merge_sort(arr)
    assert result == expected

def test_merge_sort_list_with_all_same_elements():
    """Test merge_sort with a list where all elements are identical."""
    arr = [7, 7, 7, 7]
    expected = [7, 7, 7, 7]
    result = merge_sort(arr)
    assert result == expected

def test_merge_sort_large_random_list():
    """Test merge_sort with a larger, randomly generated list."""
    import random
    data = [random.randint(-100, 100) for _ in range(20)]
    # Create a sorted version for comparison
    expected = sorted(data)
    result = merge_sort(data)
    assert result == expected

def test_merge_sort_list_with_nested_lists_behavior():
    """
    Test merge_sort behavior when elements are lists.
    Since Python's default comparison for lists is lexicographical, this tests that behavior.
    """
    arr = [[3], [1], [2]]
    # Comparison: [1] < [2] < [3]
    expected = [[1], [2], [3]]
    result = merge_sort(arr)
    assert result == expected

def test_merge_helper_basic_merge():
    """Test the merge helper function with two simple sorted lists."""
    left = [1, 3, 5]
    right = [2, 4, 6]
    # The merge function modifies the 'merged' list in place.
    # We must pass a mutable list large enough to hold the result