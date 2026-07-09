from functools import lru_cache
import pytest
from source_module import fibonacci, fibonacci_search

def test_fibonacci_base_cases():
    """Tests the base cases for the fibonacci function."""
    assert fibonacci(0) == 0
    assert fibonacci(1) == 1
    assert fibonacci(2) == 1
    assert fibonacci(5) == 5
    assert fibonacci(15) == 610

def test_fibonacci_type_error():
    """Tests that fibonacci raises TypeError for non-integer input."""
    with pytest.raises(TypeError, match="k must be an integer."):
        fibonacci('a')
    with pytest.raises(TypeError, match="k must be an integer."):
        fibonacci(1.5)

def test_fibonacci_value_error():
    """Tests that fibonacci raises ValueError for negative input."""
    with pytest.raises(ValueError, match="k integer must be greater or equal to zero."):
        fibonacci(-5)

def test_fibonacci_recursive_calculation():
    """Tests a recursive calculation for a small index."""
    # F(3) = F(2) + F(1) = 1 + 1 = 2
    assert fibonacci(3) == 2
    # F(4) = F(3) + F(2) = 2 + 1 = 3
    assert fibonacci(4) == 3

def test_fibonacci_large_index():
    """Tests a larger index to ensure calculation stability (though recursion depth might be an issue for very large k)."""
    # F(20) = 6765
    assert fibonacci(20) == 6765

def test_fibonacci_search_found_at_start():
    """Tests fibonacci_search when the value is the first element."""
    arr = [4, 5, 6, 7]
    assert fibonacci_search(arr, 4) == 0

def test_fibonacci_search_found_in_middle():
    """Tests fibonacci_search when the value is in the middle of the array."""
    arr = [4, 5, 6, 7]
    assert fibonacci_search(arr, 6) == 2

def test_fibonacci_search_found_at_end():
    """Tests fibonacci_search when the value is the last element."""
    arr = [4, 5, 6, 7]
    assert fibonacci_search(arr, 7) == 3

def test_fibonacci_search_not_found_smaller():
    """Tests fibonacci_search when the value is smaller than all elements."""
    arr = [4, 5, 6, 7]
    assert fibonacci_search(arr, -10) == -1

def test_fibonacci_search_not_found_larger():
    """Tests fibonacci_search when the value is larger than all elements."""
    arr = [4, 5, 6, 7]
    assert fibonacci_search(arr, 8) == -1

def test_fibonacci_search_single_element_found():
    """Tests fibonacci_search on a single-element array where the element is found."""
    arr = [5]
    assert fibonacci_search(arr, 5) == 0

def test_fibonacci_search_empty_array():
    """Tests fibonacci_search on an empty array."""
    # Based on doctest: fibonacci_search([], 9) -> fibonacci_search(list(range(100)), 63)
    # The doctest seems to imply that if the array is empty, it should behave like a search on a large array,
    # but the implementation logic for empty array needs careful tracing.
    # If arr is empty, len_list = 0. The first while loop finds fibb_k=0 (since fib(0)=0 < 0 is false, fib(1)=1 >= 0).
    # Then the second loop condition (fibb_k > 0) is immediately false. Returns -1.
    assert fibonacci_search([], 9) == -1

def test_fibonacci_search_float_elements_found():
    """Tests fibonacci_search with float elements."""
    arr = [.1, .4, 7]
    assert fibonacci_search(arr, .4) == 1