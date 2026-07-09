from unittest.mock import call
import pytest
from source_module import heapify, heap_sort

def test_heapify_first_call_reordering():
    """
    Tests the first call to heapify on [1, 4, 3, 5, 2] as per doctest.
    """
    unsorted = [1, 4, 3, 5, 2]
    heapify(unsorted, 0, len(unsorted))
    # Expected result from doctest: [4, 5, 3, 1, 2]
    assert unsorted == [4, 5, 3, 1, 2]

def test_heapify_second_call_reordering():
    """
    Tests the second call to heapify on the result of the first call,
    as per doctest.
    """
    # Start with the state after the first call's expected result for consistency
    unsorted = [4, 5, 3, 1, 2]
    heapify(unsorted, 0, len(unsorted))
    # Expected result from doctest: [5, 4, 3, 1, 2]
    assert unsorted == [5, 4, 3, 1, 2]

def test_heapify_simple_case():
    """
    Tests heapify on a simple list where the root needs to move down.
    """
    unsorted = [10, 5, 8]
    # heap_size is 3
    heapify(unsorted, 0, 3)
    # 10 is root. Left child (5) < 10. Right child (8) < 10. No swap.
    assert unsorted == [10, 5, 8]

def test_heapify_simple_case_with_swap():
    """
    Tests heapify where a swap occurs at the root level.
    """
    unsorted = [1, 8, 5]
    # heap_size is 3
    heapify(unsorted, 0, 3)
    # 8 > 1, so swap 1 and 8. List becomes [8, 1, 5]. Recurse on index 1.
    # Index 1 (value 1). Left index 3 (out of bounds). Right index 4 (out of bounds). No further change.
    assert unsorted == [8, 1, 5]

def test_heapify_empty_list_edge_case():
    """
    Tests heapify on an empty list (should handle gracefully, though constraints imply non-empty).
    """
    unsorted = []
    # heap_size is 0
    heapify(unsorted, 0, 0)
    assert unsorted == []

def test_heap_sort_empty_list():
    """
    Tests heap_sort on an empty list, expecting an empty list back.
    """
    unsorted = []
    expected = []
    result = heap_sort(unsorted)
    assert result == expected

def test_heap_sort_simple_case_with_duplicates():
    """
    Tests heap_sort with duplicates, based on doctest example.
    """
    unsorted = [0, 5, 3, 2, 2]
    # Expected result from doctest: [0, 2, 2, 3, 5]
    expected = [0, 2, 2, 3, 5]
    result = heap_sort(unsorted)
    assert result == expected

def test_heap_sort_negative_numbers():
    """
    Tests heap_sort with negative numbers, based on doctest example.
    """
    unsorted = [-2, -5, -45]
    # Expected result from doctest: [-45, -5, -2] (Ascending order)
    expected = [-45, -5, -2]
    result = heap_sort(unsorted)
    assert result == expected

def test_heap_sort_complex_case():
    """
    Tests heap_sort with a complex list of positive and negative integers,
    based on the long doctest example.
    """
    unsorted = [3, 7, 9, 28, 123, -5, 8, -30, -200, 0, 4]
    # Expected result from doctest