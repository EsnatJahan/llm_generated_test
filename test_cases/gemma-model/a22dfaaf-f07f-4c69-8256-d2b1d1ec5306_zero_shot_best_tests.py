import pytest
from source_module import binary_search, binary_search_recur

def test_binary_search_finds_element_in_middle():
    """Test binary_search when the query is found in the middle of the array."""
    array = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
    query = 23
    # Expected index of 23 is 5
    assert binary_search(array, query) == 5

def test_binary_search_finds_first_element():
    """Test binary_search when the query is the first element."""
    array = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
    query = 2
    # Expected index of 2 is 0
    assert binary_search(array, query) == 0

def test_binary_search_finds_last_element():
    """Test binary_search when the query is the last element."""
    array = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
    query = 91
    # Expected index of 91 is 9
    assert binary_search(array, query) == 9

def test_binary_search_element_not_present():
    """Test binary_search when the query is not present in the array."""
    array = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
    query = 10
    # Expected return value is None
    assert binary_search(array, query) is None

def test_binary_search_empty_array():
    """Test binary_search on an empty array."""
    array = []
    query = 5
    # Expected return value is None
    assert binary_search(array, query) is None

def test_binary_search_single_element_found():
    """Test binary_search on an array with a single element where the query is found."""
    array = [42]
    query = 42
    # Expected index is 0
    assert binary_search(array, query) == 0

def test_binary_search_single_element_not_found():
    """Test binary_search on an array with a single element where the query is not found."""
    array = [42]
    query = 10
    # Expected return value is None
    assert binary_search(array, query) is None

def test_binary_search_even_length_array_found():
    """Test binary_search on an even-length array where the element is found."""
    array = [1, 3, 5, 7]
    query = 5
    # Expected index of 5 is 2
    assert binary_search(array, query) == 2

def test_binary_search_odd_length_array_found():
    """Test binary_search on an odd-length array where the element is found."""
    array = [10, 20, 30, 40, 50]
    query = 30
    # Expected index of 30 is 2
    assert binary_search(array, query) == 2

def test_binary_search_element_smaller_than_all():
    """Test binary_search when the query is smaller than the smallest element."""
    array = [10, 20, 30, 40]
    query = 5
    # Expected return value is None
    assert binary_search(array, query) is None

def test_binary_search_element_larger_than_all():
    """Test binary_search when the query is larger than the largest element."""
    array = [10, 20, 30, 40]
    query = 50
    # Expected return value is None
    assert binary_search(array, query) is None

def test_binary_search_with_duplicates_handling():
    """Test binary_search behavior when duplicates are present (it finds *an* index)."""

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import binary_search, binary_search_recur

def test_binary_search_finds_element_in_middle():
    """Test binary_search when the query is found in the middle of an array."""
    array = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
    query = 23
    # Expected index of 23 is 5
    assert binary_search(array, query) == 5

def test_binary_search_finds_first_element():
    """Test binary_search when the query is the first element."""
    array = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
    query = 2
    # Expected index of 2 is 0
    assert binary_search(array, query) == 0

def test_binary_search_finds_last_element():
    """Test binary_search when the query is the last element."""
    array = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
    query = 91
    # Expected index of 91 is 9
    assert binary_search(array, query) == 9

def test_binary_search_element_not_present():
    """Test binary_search when the query is not present in the array."""
    array = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
    query = 10
    # Expected return value is None
    assert binary_search(array, query) is None

def test_binary_search_empty_array():
    """Test binary_search with an empty array."""
    array = []
    query = 5
    # Expected return value is None
    assert binary_search(array, query) is None

def test_binary_search_single_element_found():
    """Test binary_search with a single-element array where the element is found."""
    array = [42]
    query = 42
    # Expected index is 0
    assert binary_search(array, query) == 0

def test_binary_search_single_element_not_found():
    """Test binary_search with a single-element array where the element is not found."""
    array = [42]
    query = 10
    # Expected return value is None
    assert binary_search(array, query) is None

def test_binary_search_even_length_found():
    """Test binary_search on an even length array where the element is found."""
    array = [1, 3, 5, 7]
    query = 5
    # Expected index of 5 is 2
    assert binary_search(array, query) == 2

def test_binary_search_even_length_not_found():
    """Test binary_search on an even length array where the element is not found."""
    array = [1, 3, 5, 7]
    query = 4
    # Expected return value is None
    assert binary_search(array, query) is None

def test_binary_search_boundary_low_equals_high_found():
    """Test binary_search where low and high converge to the same index and the element is found."""
    array = [10, 20, 30]
    query = 20
    # Expected index is 1
    assert binary_search(array, query) == 1

def test_binary_search_boundary_low_equals_high_not_found():
    """Test binary_search where low and high converge to the same index and the element is not found."""
    array = [10, 20, 30]
    query = 25
    # Expected return value is None
    assert binary_search(array, query) is None

def test_binary_search_recur_found_middle():
    """Test binary_search_recur when the query is found in the middle, ensuring recursive calls work."""