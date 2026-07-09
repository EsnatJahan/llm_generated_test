from unittest.mock import call
import pytest
from source_module import heapify, heap_sort

def test_heapify_first_call_behavior():
    """Tests the first call to heapify based on the first doctest example."""
    unsorted = [1, 4, 3, 5, 2]
    # Expected result after first call: [4, 5, 3, 1, 2]
    heapify(unsorted, 0, len(unsorted))
    assert unsorted == [4, 5, 3, 1, 2]

def test_heapify_second_call_behavior():
    """Tests the second call to heapify based on the second doctest example."""
    # Start with the state from the first call's expected result for consistency,
    # although the doctest implies it starts from the initial state again.
    # We test the second doctest explicitly.
    unsorted = [4, 5, 3, 1, 2]
    # Expected result after second call: [5, 4, 3, 1, 2]
    heapify(unsorted, 0, len(unsorted))
    assert unsorted == [5, 4, 3, 1, 2]

def test_heapify_simple_case():
    """Tests heapify on a small list where the root needs to be swapped."""
    unsorted = [10, 5, 8]
    # Initial: index=0 (10). Left=1 (5), Right=2 (8). Largest is index 2 (8). Swap 10 and 8.
    heapify(unsorted, 0, len(unsorted))
    assert unsorted == [8, 5, 10]

def test_heapify_no_swap_needed():
    """Tests heapify when the list is already a valid max-heap."""
    unsorted = [10, 5, 8]  # 10 is root, 5 and 8 are children. 10 is largest.
    # Since 10 is the largest, no swap should occur.
    heapify(unsorted, 0, len(unsorted))
    assert unsorted == [10, 5, 8]

def test_heapify_empty_list_boundary():
    """Tests heapify behavior on an empty list (should not crash)."""
    unsorted = []
    # heap_size will be 0, index 0 is out of bounds for logic, but should handle gracefully.
    # The function relies on heap_size check.
    try:
        heapify(unsorted, 0, 0)
        assert unsorted == []
    except IndexError:
        pytest.fail("heapify raised IndexError on empty list.")

def test_heapify_single_element():
    """Tests heapify on a list with only one element."""
    unsorted = [42]
    heapify(unsorted, 0, 1)
    assert unsorted == [42]

def test_heap_sort_empty_list():
    """Tests heap_sort on an empty list."""
    assert heap_sort([]) == []

def test_heap_sort_simple_positive_numbers():
    """Tests heap_sort with a simple list of positive integers."""
    input_list = [0, 5, 3, 2, 2]
    expected = [0, 2, 2, 3, 5]
    assert heap_sort(input_list) == expected

def test_heap_sort_negative_numbers():
    """Tests heap_sort with negative integers."""
    input_list = [-2, -5, -45]
    expected = [-45, -5, -2]
    assert heap_sort(input_list) == expected

def test_heap_sort_complex_mixed_numbers():
    """Tests heap_sort with a complex list containing positive, negative, and zero values."""
    input_list = [3, 7, 9, 28, 123, -5, 8, -30, -200, 0, 4]
    expected = [-200, -30, -5, 0, 3, 4, 7, 8, 9, 28, 123]
    assert heap_sort(input_list) == expected

# --- New tests from Iteration 2 ---
from unittest.mock import call
import pytest
from unittest.mock import patch
from source_module import heapify, heap_sort

def test_heapify_doc_example_first_call():
    """
    Test heapify behavior based on the first doctest example:
    unsorted = [1, 4, 3, 5, 2] -> heapify(unsorted, 0, 5) should result in [4, 5, 3, 1, 2]
    """
    unsorted = [1, 4, 3, 5, 2]
    heapify(unsorted, 0, len(unsorted))
    assert unsorted == [4, 5, 3, 1, 2]

def test_heapify_doc_example_second_call():
    """
    Test heapify behavior based on the second doctest example:
    unsorted = [1, 4, 3, 5, 2] -> heapify(unsorted, 0, 5) should result in [5, 4, 3, 1, 2]
    """
    unsorted = [1, 4, 3, 5, 2]
    heapify(unsorted, 0, len(unsorted))
    assert unsorted == [5, 4, 3, 1, 2]

def test_heapify_no_swap_needed():
    """
    Test heapify when the list is already a valid max-heap (no swaps should occur).
    This covers the case where the root is already the largest element.
    """
    unsorted = [5, 4, 3, 1, 2]
    # We call heapify on the root (index 0) with the full size
    original_unsorted = list(unsorted)
    heapify(unsorted, 0, len(unsorted))
    assert unsorted == original_unsorted

def test_heapify_simple_case_with_swap():
    """
    Test heapify on a simple list where a swap is definitely required.
    Input: [1, 4, 3, 5, 2]. Root 1 should swap with 5 (index 3).
    """
    unsorted = [1, 4, 3, 5, 2]
    heapify(unsorted, 0, len(unsorted))
    # Expected result based on doctest: [4, 5, 3, 1, 2]
    assert unsorted == [4, 5, 3, 1, 2]

def test_heapify_no_swap_needed_internal():
    """
    Test heapify on a list that is already a valid heap structure internally,
    ensuring recursive calls terminate correctly without unnecessary swaps.
    """
    unsorted = [10, 5, 8, 1, 2, 3]
    original_unsorted = list(unsorted)
    heapify(unsorted, 0, len(unsorted))
    assert unsorted == original_unsorted

def test_heapify_empty_list_boundary():
    """
    Test heapify with an empty list. Should handle boundary conditions gracefully (no crash).
    """
    unsorted = []
    try:
        heapify(unsorted, 0, 0)
        assert unsorted == []
    except IndexError:
        pytest.fail("heapify raised IndexError on empty list.")

def test_heapify_single_element():
    """
    Test heapify with a list containing only one element.
    This is a boundary case for heap operations.
    """
    unsorted = [42]
    original_unsorted = list(unsorted)
    heapify(unsorted, 0, 1)
    assert unsorted == original_unsorted

def test_heapify_with_negative_numbers():
    """
    Test heapify functionality with negative integers to ensure comparison logic holds.
    Input: [-2, -5, -45]. Root -2 should swap with -45 (the largest element in magnitude, smallest value).
    """
    unsorted = [-2, -5, -45]
    heapify(unsorted, 0, len(unsorted))
    # Expected: [-45, -5, -2] (Since -45 is the smallest, it should bubble up)
    assert unsorted == [-45, -5, -2]