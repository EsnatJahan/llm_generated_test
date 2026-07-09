import pytest
from source_module import limit

def test_limit_basic_filtering():
    """Test filtering an array with both min and max limits."""
    arr = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    # Expected: values between 3 and 8 inclusive
    expected = [3, 4, 5, 6, 7, 8]
    result = limit(arr, min_lim=3, max_lim=8)
    assert result == expected

def test_limit_only_min_limit():
    """Test filtering an array using only the min_lim."""
    arr = [1, 2, 3, 4, 5]
    # min_lim defaults to min(arr) which is 1. Filter keeps all >= 1.
    expected = [1, 2, 3, 4, 5]
    result = limit(arr, min_lim=1)
    assert result == expected

def test_limit_only_max_limit():
    """Test filtering an array using only the max_lim."""
    arr = [1, 2, 3, 4, 5]
    # max_lim defaults to max(arr) which is 5. Filter keeps all <= 5.
    expected = [1, 2, 3, 4, 5]
    result = limit(arr, max_lim=5)
    assert result == expected

def test_limit_unlimit_min_only():
    """Test using 'unlimit' behavior (min_lim only) when min_lim is None."""
    arr = [1, 2, 3, 4, 5]
    # min_lim should be set to min(arr) = 1.
    expected = [1, 2, 3, 4, 5]
    result = limit(arr, min_lim=None)
    assert result == expected

def test_limit_unlimit_max_only():
    """Test using 'unlimit' behavior (max_lim only) when max_lim is None."""
    arr = [1, 2, 3, 4, 5]
    # max_lim should be set to max(arr) = 5.
    expected = [1, 2, 3, 4, 5]
    result = limit(arr, max_lim=None)
    assert result == expected

def test_limit_unlimit_both_none():
    """Test using 'unlimit' behavior when both min_lim and max_lim are None."""
    arr = [1, 2, 3, 4, 5]
    # min_lim becomes min(arr)=1, max_lim becomes max(arr)=5.
    expected = [1, 2, 3, 4, 5]
    result = limit(arr)
    assert result == expected

def test_limit_empty_array():
    """Test behavior when the input array is empty."""
    arr = []
    expected = []
    result = limit(arr, min_lim=1, max_lim=10)
    assert result == expected

def test_limit_array_with_duplicates():
    """Test filtering an array containing duplicate values."""
    arr = [1, 2, 2, 3, 4, 4, 4, 5]
    # Filter between 2 and 4 inclusive
    expected = [2, 2, 3, 4, 4, 4]
    result = limit(arr, min_lim=2, max_lim=4)
    assert result == expected

def test_limit_no_elements_match():
    """Test case where no elements fall within the specified range."""
    arr = [10, 20, 30]
    # Filter between 1 and 5 inclusive
    expected = []
    result = limit(arr, min_lim=1, max_lim=5)
    assert result == expected

def test_limit_min_greater_than_max():
    """Test case where min_lim is greater than max_lim, resulting in an empty list."""
    arr = [1, 2, 3]
    # min_lim=3, max_lim=2. The condition (3 <= x <= 2) is never met.
    expected = []