from __future__ import annotations
import pytest
from source_module import slowsort

def test_slowsort_default_range_sorts_correctly():
    """Tests slowsort with no start or end specified, relying on defaults."""
    sequence = [1, 6, 2, 5, 3, 4, 4, 5]
    expected = [1, 2, 3, 4, 4, 5, 5, 6]
    slowsort(sequence)
    assert sequence == expected

def test_slowsort_empty_sequence_remains_empty():
    """Tests slowsort on an empty list."""
    sequence = []
    expected = []
    slowsort(sequence)
    assert sequence == expected

def test_slowsort_single_element_sequence_remains_unchanged():
    """Tests slowsort on a sequence with a single element."""
    sequence = [2]
    expected = [2]
    slowsort(sequence)
    assert sequence == expected

def test_slowsort_already_sorted_sequence_remains_sorted():
    """Tests slowsort on an already sorted sequence."""
    sequence = [1, 2, 3, 4]
    expected = [1, 2, 3, 4]
    slowsort(sequence)
    assert sequence == expected

def test_slowsort_reverse_sorted_sequence_sorts_correctly():
    """Tests slowsort on a reverse sorted sequence."""
    sequence = [4, 3, 2, 1]
    expected = [1, 2, 3, 4]
    slowsort(sequence)
    assert sequence == expected

def test_slowsort_with_specific_start_and_end_indices():
    """Tests slowsort on a sub-range defined by start and end indices."""
    sequence = [9, 8, 7, 6, 5, 4, 3, 2, 1, 0]
    # Test case: slowsort(seq, 2, 7)
    # Indices 2 to 7 inclusive: [7, 6, 5, 4, 3, 2]
    # Expected result from documentation: [9, 8, 2, 3, 4, 5, 6, 7, 1, 0]
    expected = [9, 8, 2, 3, 4, 5, 6, 7, 1, 0]
    slowsort(sequence, 2, 7)
    assert sequence == expected

def test_slowsort_with_specific_end_index():
    """Tests slowsort when only the end index is provided."""
    sequence = [9, 8, 7, 6, 5, 4, 3, 2, 1, 0]
    # Test case: slowsort(seq, end=4)
    # Indices 0 to 4 inclusive: [9, 8, 7, 6, 5, 4]
    # Expected result from documentation: [5, 6, 7, 8, 9, 4, 3, 2, 1, 0]
    expected = [5, 6, 7, 8, 9, 4, 3, 2, 1, 0]
    slowsort(sequence, end=4)
    assert sequence == expected

def test_slowsort_with_specific_start_index():
    """Tests slowsort when only the start index is provided."""
    sequence = [9, 8, 7, 6, 5, 4, 3, 2, 1, 0]
    # Test case: slowsort(seq, start=5)
    # Indices 5 to 9 inclusive: [4, 3, 2, 1, 0]
    # Expected result from documentation: [9, 8, 7, 6, 5, 0, 1, 2, 3, 4]
    expected = [9, 8, 7, 6, 5, 0, 1, 2, 3, 4]
    slowsort(sequence, start=5)
    assert sequence == expected

def test_slowsort_range_smaller_than_full_list():
    """Tests slowsort on a smaller range within a larger list."""