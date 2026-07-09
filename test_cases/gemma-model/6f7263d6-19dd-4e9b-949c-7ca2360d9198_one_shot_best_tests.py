import pytest
from source_module import interpolation_search, interpolation_search_by_recursion

def test_interpolation_search_found_middle():
    """Tests interpolation_search when the item is found in the middle of a list."""
    collection = [1, 2, 3, 4, 5]
    item = 3
    assert interpolation_search(collection, item) == 2

def test_interpolation_search_found_first_element():
    """Tests interpolation_search when the item is the first element."""
    collection = [100]
    item = 100
    assert interpolation_search(collection, item) == 0

def test_interpolation_search_found_last_element():
    """Tests interpolation_search when the item is the last element."""
    collection = [1, 2, 3, 4, 5]
    item = 5
    assert interpolation_search(collection, item) == 4

def test_interpolation_search_found_in_middle_complex():
    """Tests interpolation_search with a larger, evenly spaced collection."""
    collection = [0, 5, 7, 10, 15]
    item = 7
    assert interpolation_search(collection, item) == 2

def test_interpolation_search_not_found_item_too_large():
    """Tests interpolation_search when the item is larger than any element."""
    collection = [1, 2, 3, 4, 5]
    item = 7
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
    # Since interpolation search returns *an* index, we check if it's a valid index (0-4)
    result = interpolation_search(collection, item)
    assert result in [0, 1, 2, 3, 4]

def test_interpolation_search_with_duplicates_not_found_boundary():
    """Tests interpolation_search on a list with duplicates where the item is not present near boundaries."""
    collection = [1, 2, 3, 4, 5]
    item = 0
    assert interpolation_search(collection, item) is None

def test_interpolation_search_with_duplicates_not_found_middle():
    """Tests interpolation_search on a list with duplicates where the item is not present in the middle."""
    collection = [5, 5, 5, 5, 5]
    item = 3
    assert interpolation_search(collection, item) is None

def test_interpolation_search_with_non_uniform_spacing():
    """Tests interpolation_search on a collection with non-uniform spacing."""
    collection = [1, 10, 100]
    item = 10
    assert interpolation_search(collection, item) == 1

def test_interpolation_search_with_recursion_found_first():
    """Tests interpolation_search_by_recursion when the item is the first element."""
    collection = [0, 5, 7, 10, 15]
    item = 0
    assert interpolation_search_by_recursion(collection, item) == 0

def test_interpolation_search_with_recursion_found_last():
    """Tests interpolation_search_by_recursion when the item is the last element."""

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import interpolation_search, interpolation_search_by_recursion

def test_interpolation_search_boundary_left_edge():
    """Test case for interpolation_search when searching for the first element."""
    # FIX: Ensure the logic handles the left boundary correctly, especially when item is the first element.
    assert interpolation_search([100], 100) == 0

def test_interpolation_search_boundary_right_edge():
    """Test case for interpolation_search when searching for the last element."""
    # FIX: Ensure the logic handles the right boundary correctly.
    assert interpolation_search([1, 2, 3, 4, 5], 5) == 4

def test_interpolation_search_not_found_item_too_large():
    """Test case for interpolation_search when the item is larger than the max element."""
    # This covers the case where the calculated point might exceed bounds or the loop terminates correctly.
    assert interpolation_search([1, 2, 3, 4, 5], 6) is None

def test_interpolation_search_not_found_item_too_small():
    """Test case for interpolation_search when the item is smaller than the min element."""
    # This covers the case where the calculated point might be negative or the loop terminates correctly.
    assert interpolation_search([1, 2, 3, 4, 5], 0) is None

def test_interpolation_search_empty_list():
    """Test case for interpolation_search on an empty list."""
    # This covers the empty list edge case.
    assert interpolation_search([], 1) is None

def test_interpolation_search_duplicates_not_found():
    """Test case for interpolation_search with duplicate elements where the item is not present."""
    # Based on doctest: interpolation_search([5, 5, 5, 5, 5], 3) is None
    assert interpolation_search([5, 5, 5, 5, 5], 3) is None

def test_interpolation_search_found_first_element():
    """Test case for interpolation_search finding the first element."""
    # Based on doctest: interpolation_search([100], 100) -> 0
    assert interpolation_search([100], 100) == 0

def test_interpolation_search_found_last_element():
    """Test case for interpolation_search finding the last element."""
    # Based on doctest: interpolation_search([1, 2, 3, 4, 5], 4) -> 3
    assert interpolation_search([1, 2, 3, 4, 5], 4) == 3

def test_interpolation_search_found_in_middle_complex():
    """Test case for interpolation_search finding an item in the middle."""
    # Based on doctest: interpolation_search([1, 2, 3, 4, 5], 2) -> 1
    assert interpolation_search([1, 2, 3, 4, 5], 2) == 1

def test_interpolation_search_found_in_middle_complex_2():
    """Test case for interpolation_search finding an item in the middle (different value)."""
    # Test finding 3 in [1, 2, 3, 4, 5]
    assert interpolation_search([1, 2, 3, 4, 5], 3) == 2

def test_interpolation_search_edge_case_zero_item():
    """Test case for interpolation_search when searching for 0 in a positive list."""
    # Based on doctest: interpolation_search([1, 2, 3, 4, 5], 0) is None
    assert interpolation_search([1, 2, 3, 4, 5], 0) is None

def test_interpolation_search_edge_case_out_of_bounds_high():
    """Test case for interpolation_search when item is far outside the range (high)."""
    # Based on doctest: interpolation_search([1, 2, 3, 4, 5], 7) is None
    assert interpolation_search([1, 2, 3, 4, 5], 7) is None