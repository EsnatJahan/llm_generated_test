import pytest
from source_module import limit

def test_limit_with_min_and_max_bounds():
    """Test limit function when both min_lim and max_lim are provided."""
    arr = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    min_lim = 3
    max_lim = 8
    # Expected result: values x such that 3 <= x <= 8
    expected = [3, 4, 5, 6, 7, 8]
    result = limit(arr, min_lim=min_lim, max_lim=max_lim)
    assert result == expected

def test_limit_with_only_min_bound():
    """Test limit function when only min_lim is provided (max_lim is None)."""
    arr = [1, 2, 3, 4, 5]
    min_lim = 2
    # Expected result: values x such that x >= 2
    expected = [2, 3, 4, 5]
    result = limit(arr, min_lim=min_lim)
    assert result == expected

def test_limit_with_only_max_bound():
    """Test limit function when only max_lim is provided (min_lim is None)."""
    arr = [1, 2, 3, 4, 5]
    max_lim = 3
    # Expected result: values x such that x <= 3
    expected = [1, 2, 3]
    result = limit(arr, max_lim=max_lim)
    assert result == expected

def test_limit_with_unlimit_min_only():
    """Test limit function when 'unlimit' behavior is simulated by setting min_lim to the actual minimum."""
    arr = [1, 2, 3, 4, 5]
    # If min_lim is None, it defaults to min(arr) which is 1.
    # The docstring implies 'unlimit' means using only Min or Max.
    # If we pass None for min_lim, it uses min(arr) = 1.
    min_lim = None
    max_lim = None
    # Expected result: values x such that 1 <= x <= 5 (since max_lim defaults to max(arr)=5)
    expected = [1, 2, 3, 4, 5]
    result = limit(arr, min_lim=min_lim, max_lim=max_lim)
    assert result == expected

def test_limit_with_unlimit_max_only():
    """Test limit function when 'unlimit' behavior is simulated by setting max_lim to the actual maximum."""
    arr = [1, 2, 3, 4, 5]
    min_lim = None
    max_lim = None
    # Expected result: values x such that 1 <= x <= 5
    expected = [1, 2, 3, 4, 5]
    result = limit(arr, min_lim=min_lim, max_lim=max_lim)
    assert result == expected

def test_limit_with_empty_array():
    """Test limit function with an empty input array."""
    arr = []
    result = limit(arr, min_lim=1, max_lim=10)
    assert result == []

def test_limit_with_no_bounds_provided():
    """Test limit function when no bounds are provided (min_lim=None, max_lim=None)."""
    arr = [10, 20, 30]
    # min_lim defaults to 10, max_lim defaults to 30
    expected = [10, 20, 30]
    result = limit(arr)
    assert result == expected

def test_limit_with_bounds_excluding_all():
    """Test limit function where bounds exclude all elements."""
    arr = [10, 20, 30]
    min_lim = 35
    max_lim = 40
    expected = []
    result = limit(arr, min_lim=min_lim, max_lim=max_lim)
    assert result == expected

def test_limit_with_bounds_including_all():
    """Test limit function where bounds include all elements."""