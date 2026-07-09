import pytest
from source_module import binary_search, binary_search_recur

def test_binary_search_element_found_middle():
    """Test binary_search when the query is found at the middle index."""
    array = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
    query = 16
    # 16 is at index 4
    assert binary_search(array, query) == 4

def test_binary_search_element_found_first():
    """Test binary_search when the query is the first element."""
    array = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
    query = 2
    # 2 is at index 0
    assert binary_search(array, query) == 0

def test_binary_search_element_found_last():
    """Test binary_search when the query is the last element."""
    array = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
    query = 91
    # 91 is at index 9
    assert binary_search(array, query) == 9

def test_binary_search_element_not_found():
    """Test binary_search when the query is not present in the array."""
    array = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
    query = 10
    assert binary_search(array, query) is None

def test_binary_search_empty_array():
    """Test binary_search on an empty array."""
    array = []
    query = 5
    assert binary_search(array, query) is None

def test_binary_search_single_element_found():
    """Test binary_search on an array with a single element where the element is found."""
    array = [42]
    query = 42
    assert binary_search(array, query) == 0

def test_binary_search_single_element_not_found():
    """Test binary_search on an array with a single element where the element is not found."""
    array = [42]
    query = 10
    assert binary_search(array, query) is None

def test_binary_search_even_length_not_found():
    """Test binary_search on an even-length array where the element is not found."""
    array = [1, 3, 5, 7]
    query = 4
    assert binary_search(array, query) is None

def test_binary_search_odd_length_not_found():
    """Test binary_search on an odd-length array where the element is not found."""
    array = [10, 20, 30, 40, 50]
    query = 25
    assert binary_search(array, query) is None

def test_binary_search_with_duplicates_in_sorted_array():
    """Test binary_search on a sorted array containing duplicate elements (should find *an* index)."""
    array = [1, 2, 2, 2, 5, 8]
    query = 2
    # The implementation finds the index returned by the specific mid calculation.
    # For array=[1, 2, 2, 2, 5, 8], len=6.
    # Iter 1: low=0, high=5, mid=2. array[2]=2. Returns 2.
    assert binary_search(array, query) == 2

def test_binary_search_with_negative_numbers():
    """Test binary_search with an array containing negative numbers."""
    array = [-10, -5, 0, 5, 10]
    query = -5
    # -5 is at index 1
    assert binary_search(array, query) == 1

def test_binary_search_with_large_numbers():
    """Test binary_search with larger integer values."""

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import binary_search, binary_search_recur

def test_binary_search_element_found_middle():
    """Test binary_search when the query is found at the middle index."""
    array = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
    query = 23
    # Expected return is the index of 23, which is 5
    assert binary_search(array, query) == 5

def test_binary_search_element_found_first():
    """Test binary_search when the query is the first element."""
    array = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
    query = 2
    # Expected return is the index of 2, which is 0
    assert binary_search(array, query) == 0

def test_binary_search_element_found_last():
    """Test binary_search when the query is the last element."""
    array = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
    query = 91
    # Expected return is the index of 91, which is 9
    assert binary_search(array, query) == 9

def test_binary_search_element_not_found():
    """Test binary_search when the query is not present in the array."""
    array = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
    query = 100
    # Expected return is None
    assert binary_search(array, query) is None

def test_binary_search_empty_array():
    """Test binary_search with an empty array."""
    array = []
    query = 5
    # Expected return is None
    assert binary_search(array, query) is None

def test_binary_search_single_element_found():
    """Test binary_search with a single-element array where the element is found."""
    array = [42]
    query = 42
    # Expected return is 0
    assert binary_search(array, query) == 0

def test_binary_search_single_element_not_found():
    """Test binary_search with a single-element array where the element is not found."""
    array = [42]
    query = 10
    # Expected return is None
    assert binary_search(array, query) is None

def test_binary_search_even_length_found_first():
    """Test binary_search on an even length array, finding the first element."""
    array = [1, 3, 5, 7]
    query = 1
    # Expected return is 0
    assert binary_search(array, query) == 0

def test_binary_search_even_length_found_last():
    """Test binary_search on an even length array, finding the last element."""
    array = [1, 3, 5, 7]
    query = 7
    # Expected return is 3
    assert binary_search(array, query) == 3

# --- Tests for binary_search_recur ---

def test_binary_search_recur_element_found_middle():
    """Test binary_search_recur when the query is found at the middle."""
    array = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
    low, high = 0, 9
    val = 23
    # Expected return is the index of 23, which is 5
    assert binary_search_recur(array, low, high, val) == 5

def test_binary_search_recur_element_found_first():
    """Test binary_search_recur when the query is the first element."""
    array = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]