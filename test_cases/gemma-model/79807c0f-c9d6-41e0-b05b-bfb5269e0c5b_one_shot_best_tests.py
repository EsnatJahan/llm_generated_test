from __future__ import annotations
import pytest
from source_module import slowsort

def test_slowsort_default_behavior_full_sort():
    """Tests slowsort with no arguments, expecting a full sort."""
    seq = [1, 6, 2, 5, 3, 4, 4, 5]
    slowsort(seq)
    assert seq == [1, 2, 3, 4, 4, 5, 5, 6]

def test_slowsort_empty_list():
    """Tests slowsort on an empty list."""
    seq = []
    slowsort(seq)
    assert seq == []

def test_slowsort_single_element_list():
    """Tests slowsort on a list with a single element."""
    seq = [2]
    slowsort(seq)
    assert seq == [2]

def test_slowsort_already_sorted_list():
    """Tests slowsort on an already sorted list."""
    seq = [1, 2, 3, 4]
    slowsort(seq)
    assert seq == [1, 2, 3, 4]

def test_slowsort_reverse_sorted_list():
    """Tests slowsort on a reverse sorted list."""
    seq = [4, 3, 2, 1]
    slowsort(seq)
    assert seq == [1, 2, 3, 4]

def test_slowsort_with_specific_start_and_end():
    """Tests slowsort on a sub-range [2, 7] of a larger list."""
    seq = [9, 8, 7, 6, 5, 4, 3, 2, 1, 0]
    # Expected: [9, 8, 2, 3, 4, 5, 6, 7, 1, 0]
    slowsort(seq, 2, 7)
    assert seq == [9, 8, 2, 3, 4, 5, 6, 7, 1, 0]

def test_slowsort_with_specific_end():
    """Tests slowsort when only 'end' is specified (default start=0)."""
    seq = [9, 8, 7, 6, 5, 4, 3, 2, 1, 0]
    # Expected: [5, 6, 7, 8, 9, 4, 3, 2, 1, 0] (end=4)
    slowsort(seq, end=4)
    assert seq == [5, 6, 7, 8, 9, 4, 3, 2, 1, 0]

def test_slowsort_with_specific_start():
    """Tests slowsort when only 'start' is specified (default end=len-1)."""
    seq = [9, 8, 7, 6, 5, 4, 3, 2, 1, 0]
    # Expected: [9, 8, 7, 6, 5, 0, 1, 2, 3, 4] (start=5)
    slowsort(seq, start=5)
    assert seq == [9, 8, 7, 6, 5, 0, 1, 2, 3, 4]

def test_slowsort_sub_array_sort():
    """Tests slowsort on a specific sub-array that needs sorting."""
    seq = [10, 5, 20, 15]
    # Sort indices 1 to 3 (5, 20, 15)
    # Initial: [10, 5, 20, 15]
    # Expected result after sorting [1..3]: [10, 5, 15, 20]
    slowsort(seq, start=1, end=3)
    assert seq == [10, 5, 15, 20]

def test_slowsort_sub_array_already_sorted():
    """Tests slowsort on a sub-array that is already sorted."""
    seq = [10, 20, 30, 40]
    slowsort(seq, start=1, end=2)