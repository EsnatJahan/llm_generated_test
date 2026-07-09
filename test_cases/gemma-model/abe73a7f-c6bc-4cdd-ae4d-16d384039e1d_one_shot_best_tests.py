from __future__ import annotations
import pytest
from source_module import rec_insertion_sort, insert_next

def test_rec_insertion_sort_example_one():
    """Tests rec_insertion_sort with a collection containing duplicates."""
    col = [1, 2, 1]
    rec_insertion_sort(col, len(col))
    assert col == [1, 1, 2]

def test_rec_insertion_sort_example_two():
    """Tests rec_insertion_sort with a collection of mixed positive and negative numbers."""
    col = [2, 1, 0, -1, -2]
    rec_insertion_sort(col, len(col))
    assert col == [-2, -1, 0, 1, 2]

def test_rec_insertion_sort_single_element():
    """Tests rec_insertion_sort with a single-element list."""
    col = [1]
    rec_insertion_sort(col, len(col))
    assert col == [1]

def test_rec_insertion_sort_already_sorted():
    """Tests rec_insertion_sort with an already sorted list (should remain unchanged)."""
    col = [1, 2, 3, 4]
    original_col = list(col)
    rec_insertion_sort(col, len(col))
    assert col == original_col

def test_rec_insertion_sort_empty_list():
    """Tests rec_insertion_sort with an empty list."""
    col = []
    rec_insertion_sort(col, len(col))
    assert col == []

def test_insert_next_example_one():
    """Tests insert_next based on the first doctest example."""
    col = [3, 2, 4, 2]
    insert_next(col, 1)
    assert col == [2, 3, 4, 2]

def test_insert_next_example_two():
    """Tests insert_next based on the second doctest example."""
    # Note: The doctest implies that if collection[index - 1] <= collection[index], it returns immediately.
    # For [3, 2, 3] and index=2: collection[1]=2, collection[2]=3. Since 2 <= 3, it should return immediately.
    col = [3, 2, 3]
    insert_next(col, 2)
    assert col == [3, 2, 3]

def test_insert_next_empty_list():
    """Tests insert_next on an empty list."""
    col = []
    insert_next(col, 1)
    assert col == []

def test_insert_next_no_swap_needed_already_sorted():
    """Tests insert_next when elements are already in ascending order."""
    col = [1, 5, 10]
    # index=1: collection[0]=1, collection[1]=5. 1 <= 5, so it should return immediately.
    insert_next(col, 1)
    assert col == [1, 5, 10]

def test_insert_next_no_swap_needed_equal_elements():
    """Tests insert_next when adjacent elements are equal."""
    col = [1, 5, 5, 10]
    # index=2: collection[1]=5, collection[2]=5. 5 <= 5, so it should return immediately.
    insert_next(col, 2)
    assert col == [1, 5, 5, 10]

def test_insert_next_swap_required():
    """Tests insert_next when adjacent elements are out of order and a swap occurs."""
    col = [3, 2, 4, 2]
    # index=1: collection[0]=3, collection[1]=2. 3 > 2, so swap occurs.
    insert_next(col, 1)
    assert col == [2, 3, 4, 2]

def test_insert_next_swap_required_later_index():
    """Tests insert_next where the swap happens further down the list."""
    col = [5, 1, 3]
    # index=2: collection[1]=1, collection[2]=3. 1 <= 3, so it should return immediately based on the logic:
    # if index >= len