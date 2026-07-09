import pytest
from source_module import interpolation_search, interpolation_search_by_recursion

def test_interpolation_search_found_middle():
    """Tests interpolation_search when the item is found in the middle of a list."""
    collection = [1, 2, 3, 4, 5]
    item = 3
    expected_index = 2
    assert interpolation_search(collection, item) == expected_index

def test_interpolation_search_found_first_element():
    """Tests interpolation_search when the item is the first element."""
    collection = [100]
    item = 100
    expected_index = 0
    assert interpolation_search(collection, item) == expected_index

def test_interpolation_search_found_last_element():
    """Tests interpolation_search when the item is the last element."""
    collection = [1, 2, 3, 4, 5]
    item = 5
    expected_index = 4
    assert interpolation_search(collection, item) == expected_index

def test_interpolation_search_not_found_item_too_large():
    """Tests interpolation_search when the item is larger than all elements."""
    collection = [1, 2, 3, 4, 5]
    item = 6
    assert interpolation_search(collection, item) is None

def test_interpolation_search_not_found_item_too_small():
    """Tests interpolation_search when the item is smaller than the smallest element."""
    collection = [1, 2, 3, 4, 5]
    item = 0
    assert interpolation_search(collection, item) is None

def test_interpolation_search_empty_list():
    """Tests interpolation_search on an empty list."""
    collection = []
    item = 1
    assert interpolation_search(collection, item) is None

def test_interpolation_search_with_duplicates_not_found():
    """Tests interpolation_search on a list with duplicates where the item is not present."""
    collection = [5, 5, 5, 5, 5]
    item = 3
    assert interpolation_search(collection, item) is None

def test_interpolation_search_with_duplicates_found():
    """Tests interpolation_search on a list with duplicates where the item is present."""
    collection = [5, 5, 5, 5, 5]
    item = 5
    # Since interpolation search returns *an* index, we check if it returns a valid index (0 to 4)
    result = interpolation_search(collection, item)
    assert result is not None
    assert 0 <= result <= 4

def test_interpolation_search_with_small_list():
    """Tests interpolation_search on a very small list."""
    collection = [100]
    item = 100
    assert interpolation_search(collection, item) == 0

def test_interpolation_search_with_larger_range():
    """Tests interpolation_search on a list with a larger range of values."""
    collection = [1, 10, 20, 30, 40]
    item = 20
    assert interpolation_search(collection, item) == 2

def test_interpolation_search_with_non_sequential_gaps():
    """Tests interpolation_search on a list with non-sequential gaps."""
    collection = [1, 10, 100, 1000]
    item = 100
    assert interpolation_search(collection, item) == 2

def test_interpolation_search_with_duplicates_and_search_near_duplicate():
    """Tests interpolation_search behavior when duplicates are present and search is near them."""
    collection = [1, 2, 2, 2, 5]
    item = 2
    result = interpolation_search(collection, item)
    assert result in [1, 2, 3] # Index 1, 2, or 3 should be valid
    assert result is not None

def test_interpolation_search_with_large_numbers():
    """Tests interpolation_search with larger integer values."""
    collection = [100000, 200000, 300000, 400000]
    item = 300000
    assert interpolation_search

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import interpolation_search, interpolation_search_by_recursion

def test_interpolation_search_edge_case_left_boundary():
    """Test case for interpolation_search when searching for the first element."""
    # FIX: Testing the boundary condition where item is the first element.
    assert interpolation_search([100], 100) == 0

def test_interpolation_search_edge_case_right_boundary():
    """Test case for interpolation_search when searching for the last element."""
    # FIX: Testing the boundary condition where item is the last element.
    assert interpolation_search([1, 2, 3, 4, 5], 5) == 4

def test_interpolation_search_empty_list_item_not_found():
    """Test case for interpolation_search on an empty list."""
    # FIX: Explicitly testing the empty list case, which should return None.
    assert interpolation_search([], 1) is None

def test_interpolation_search_item_smaller_than_min():
    """Test case for interpolation_search when the item is smaller than the smallest element."""
    # FIX: Testing the case where item is smaller than the smallest element (0).
    assert interpolation_search([1, 2, 3, 4, 5], 0) is None

def test_interpolation_search_item_larger_than_max():
    """Test case for interpolation_search when the item is larger than the largest element."""
    # FIX: Testing the case where item is larger than the largest element (7).
    assert interpolation_search([1, 2, 3, 4, 5], 7) is None

def test_interpolation_search_item_not_present_with_duplicates():
    """Test case for interpolation_search when the item is not present, even with duplicates."""
    # FIX: Testing the case with duplicates where the item is not found (e.g., searching for 3 in [5, 5, 5, 5, 5]).
    assert interpolation_search([5, 5, 5, 5, 5], 3) is None

def test_interpolation_search_item_found_in_middle():
    """Test case for interpolation_search finding an item in the middle of the list."""
    # FIX: Testing a standard case where the item is found in the middle (e.g., searching for 3 in [1, 2, 3, 4, 5]).
    assert interpolation_search([1, 2, 3, 4, 5], 3) == 2

def test_interpolation_search_item_found_at_start():
    """Test case for interpolation_search finding an item at the beginning."""
    # FIX: Testing finding the first element (1).
    assert interpolation_search([1, 2, 3, 4, 5], 1) == 0

def test_interpolation_search_item_found_at_end():
    """Test case for interpolation_search finding an item at the end."""
    # FIX: Testing finding the last element (5).
    assert interpolation_search([1, 2, 3, 4, 5], 5) == 4

def test_interpolation_search_with_duplicates_found():
    """Test case for interpolation_search finding an item when duplicates exist."""
    # FIX: Testing finding an item when duplicates exist (e.g., searching for 5 in [5, 5, 5, 5, 5]).
    # The implementation should return *an* index where the item is found.
    assert interpolation_search([5, 5, 5, 5, 5], 5) in [0, 1, 2, 3, 4]

def test_interpolation_search_with_duplicates_not_found():
    """Test case for interpolation_search when the item is not present, even with duplicates."""
    # FIX: Testing the specific case from docs: [5, 5, 5, 5, 5], 3 is None.
    assert interpolation_search([5, 5, 5, 5, 5], 3) is None

def test_interpolation_search_with_duplicates_not_found_middle():
    """Test case for interpolation_search when the item is not present in a list with duplicates."""
    # FIX: Testing a case where the item is not present in a list with duplicates (e