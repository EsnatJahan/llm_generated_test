import pytest
from source_module import stalin_sort

def test_stalin_sort_example_case_1():
    """Tests the sorting with a mixed sequence based on the first doctest example."""
    sequence = [4, 3, 5, 2, 1, 7]
    expected = [4, 5, 7]
    assert stalin_sort(sequence) == expected

def test_stalin_sort_already_sorted():
    """Tests the case where the input sequence is already sorted."""
    sequence = [1, 2, 3, 4]
    expected = [1, 2, 3, 4]
    assert stalin_sort(sequence) == expected

def test_stalin_sort_with_duplicates():
    """Tests the sorting when the sequence contains duplicate elements."""
    sequence = [4, 5, 5, 2, 3]
    expected = [4, 5, 5]
    assert stalin_sort(sequence) == expected

def test_stalin_sort_with_large_jumps():
    """Tests a case where elements are significantly out of order."""
    sequence = [6, 11, 12, 4, 1, 5]
    expected = [6, 11, 12]
    assert stalin_sort(sequence) == expected

def test_stalin_sort_with_leading_discard():
    """Tests a case where the first element is the largest and subsequent elements are smaller."""
    sequence = [5, 0, 4, 3]
    expected = [5]
    assert stalin_sort(sequence) == expected

def test_stalin_sort_strictly_decreasing():
    """Tests a strictly decreasing sequence where only the first element should remain."""
    sequence = [5, 4, 3, 2, 1]
    expected = [5]
    assert stalin_sort(sequence) == expected

def test_stalin_sort_already_sorted_long():
    """Tests a longer sequence that is already sorted."""
    sequence = [1, 2, 3, 4, 5]
    expected = [1, 2, 3, 4, 5]
    assert stalin_sort(sequence) == expected

def test_stalin_sort_with_intermediate_out_of_order():
    """Tests a sequence with an intermediate element that is larger than the current tail but smaller than the first element."""
    sequence = [1, 2, 8, 7, 6]
    expected = [1, 2, 8]
    assert stalin_sort(sequence) == expected

def test_stalin_sort_single_element():
    """Tests the edge case of a sequence containing only one element."""
    sequence = [42]
    expected = [42]
    assert stalin_sort(sequence) == expected

def test_stalin_sort_empty_list():
    """Tests the edge case of an empty input list (should handle index error if not guarded, but based on implementation, it will fail if sequence is empty)."""
    # Based on implementation: result = [sequence[0]] will raise IndexError for empty list.
    # We test the expected behavior based on the code structure.
    with pytest.raises(IndexError):
        stalin_sort([])