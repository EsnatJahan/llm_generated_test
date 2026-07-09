from __future__ import annotations
import pytest
from source_module import rec_insertion_sort, insert_next

def test_rec_insertion_sort_already_sorted():
    """Tests rec_insertion_sort on an already sorted list."""
    col = [1, 2, 3]
    # Since the function modifies the list in place and returns None implicitly,
    # we check the final state of the list.
    rec_insertion_sort(col, len(col))
    assert col == [1, 2, 3]

def test_rec_insertion_sort_with_duplicates():
    """Tests rec_insertion_sort with a list containing duplicates."""
    col = [1, 2, 1]
    rec_insertion_sort(col, len(col))
    assert col == [1, 1, 2]

def test_rec_insertion_sort_with_negative_and_zero():
    """Tests rec_insertion_sort with a list containing negative numbers and zero."""
    col = [2, 1, 0, -1, -2]
    rec_insertion_sort(col, len(col))
    assert col == [-2, -1, 0, 1, 2]

def test_rec_insertion_sort_single_element():
    """Tests rec_insertion_sort on a list with a single element (boundary condition)."""
    col = [1]
    rec_insertion_sort(col, len(col))
    assert col == [1]

def test_rec_insertion_sort_empty_list():
    """Tests rec_insertion_sort on an empty list (edge case)."""
    col = []
    # n will be 0, which should immediately return due to len(collection) <= 1 check
    rec_insertion_sort(col, 0)
    assert col == []

def test_insert_next_basic_swap():
    """Tests insert_next when a swap is required (normal case)."""
    col = [3, 2, 4, 2]
    # Expected: index=1. collection[0]=3, collection[1]=2. 3 > 2, so swap.
    # Expected result from doctest: [2, 3, 4, 2]
    insert_next(col, 1)
    assert col == [2, 3, 4, 2]

def test_insert_next_no_swap_needed_ascending():
    """Tests insert_next when elements are already in ascending order (no swap)."""
    col = [1, 2, 3]
    # index=1. collection[0]=1, collection[1]=2. 1 <= 2, so return immediately.
    insert_next(col, 1)
    assert col == [1, 2, 3]

def test_insert_next_no_swap_needed_equal():
    """Tests insert_next when adjacent elements are equal (no swap)."""
    col = [3, 3, 4]
    # index=1. collection[0]=3, collection[1]=3. 3 <= 3, so return immediately.
    insert_next(col, 1)
    assert col == [3, 3, 4]

def test_insert_next_swap_in_middle():
    """Tests insert_next when a swap occurs further into the list."""
    col = [5, 1, 4, 2]
    # index=2. collection[1]=1, collection[2]=4. 1 <= 4, so return immediately (Wait, doctest implies swap happens)
    # Let's re-read insert_next logic:
    # if index >= len(collection) or collection[index - 1] <= collection[index]: return
    # If col = [5, 1, 4, 2], index=2. collection[1]=1, collection[2]=4. 1 <= 4 is True. It should return.
    # Let's test a case that forces a swap based on the logic.
    col_swap = [5, 4, 1, 2]
    # index=2. collection[1]=4, collection[2]=1. 4 <= 1 is False. Swap occurs.
    # Swap 4 and 1 -> [5, 1, 4, 2]
    insert_next(col_swap, 2)