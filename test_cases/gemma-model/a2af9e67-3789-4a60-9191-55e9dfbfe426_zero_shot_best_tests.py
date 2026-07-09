from functools import lru_cache
import pytest
from source_module import fibonacci, fibonacci_search

def test_fibonacci_base_cases():
    """Test the base cases for the fibonacci function."""
    assert fibonacci(0) == 0
    assert fibonacci(1) == 1

def test_fibonacci_known_values():
    """Test fibonacci function against known values from doctests."""
    assert fibonacci(2) == 1
    assert fibonacci(5) == 5
    assert fibonacci(15) == 610

def test_fibonacci_type_error():
    """Test that fibonacci raises TypeError for non-integer input."""
    with pytest.raises(TypeError, match="k must be an integer."):
        fibonacci('a')
    with pytest.raises(TypeError, match="k must be an integer."):
        fibonacci(1.5)

def test_fibonacci_value_error():
    """Test that fibonacci raises ValueError for negative input."""
    with pytest.raises(ValueError, match="k integer must be greater or equal to zero."):
        fibonacci(-5)

def test_fibonacci_lru_cache_performance():
    """Test that fibonacci uses lru_cache (implicitly tested by repeated calls,
    but we ensure correctness)."""
    # This test primarily ensures the function works correctly, relying on lru_cache
    # for performance benefits in repeated calls.
    assert fibonacci(15) == 610

def test_fibonacci_search_found_at_start():
    """Test fibonacci_search when the value is the first element."""
    arr = [4, 5, 6, 7]
    val = 4
    expected_index = 0
    assert fibonacci_search(arr, val) == expected_index

def test_fibonacci_search_found_in_middle():
    """Test fibonacci_search when the value is in the middle of the array."""
    arr = [4, 5, 6, 7]
    val = 6
    # Based on logic, index 2
    assert fibonacci_search(arr, val) == 2

def test_fibonacci_search_found_at_end():
    """Test fibonacci_search when the value is the last element."""
    arr = [4, 5, 6, 7]
    val = 7
    # Based on logic, index 3
    assert fibonacci_search(arr, val) == 3

def test_fibonacci_search_not_found_smaller_than_min():
    """Test fibonacci_search when the value is smaller than all elements."""
    arr = [4, 5, 6, 7]
    val = -10
    assert fibonacci_search(arr, val) == -1

def test_fibonacci_search_not_found_larger_than_max():
    """Test fibonacci_search when the value is larger than all elements."""
    arr = [4, 5, 6, 7]
    val = 8
    assert fibonacci_search(arr, val) == -1

def test_fibonacci_search_single_element_found():
    """Test fibonacci_search on a single element array where the value is present."""
    arr = [5]
    val = 5
    assert fibonacci_search(arr, val) == 0

def test_fibonacci_search_single_element_not_found():
    """Test fibonacci_search on a single element array where the value is not present."""
    arr = [5]
    val = 10
    assert fibonacci_search(arr, val) == -1

def test_fibonacci_search_string_elements_found():
    """Test fibonacci_search with string elements."""
    arr = ['a', 'c', 'd']
    val = 'c'
    assert fibonacci_search(arr, val) == 1

def test_fibonacci_search_string_elements_not_found():
    """Test fibonacci_search with string elements when value is not present."""
    arr = ['a', 'c', 'd']
    val = 'f'
    assert fibonacci_search(arr, val) == -1

def test_fibonacci_search_float_elements_found():
    """Test fibonacci_search with float elements."""
    arr = [.1, .4, 7]
    val

# --- New tests from Iteration 2 ---
from unittest.mock import call
from functools import lru_cache
import pytest
from unittest.mock import patch
from source_module import fibonacci, fibonacci_search

def test_fibonacci_search_not_found_returns_minus_one():
    """
    FIX: Ensure the function correctly returns -1 when the value is not present in the array,
    testing a case not explicitly covered by the provided doctests.
    """
    # Arrange
    arr = [1, 3, 5, 7, 9]
    val = 4
    expected = -1

    # Act
    result = fibonacci_search(arr, val)

    # Assert
    assert result == expected

def test_fibonacci_search_found_at_end():
    """
    FIX: Test a case where the element is the last element of the array.
    This ensures the loop terminates correctly when the last element is found.
    """
    # Arrange
    arr = [10, 20, 30, 40]
    val = 40
    expected = 3

    # Act
    result = fibonacci_search(arr, val)

    # Assert
    assert result == expected

def test_fibonacci_search_value_smaller_than_all():
    """
    FIX: Test the scenario where the search value is smaller than the smallest element,
    which should lead to the loop terminating and returning -1.
    """
    # Arrange
    arr = [10, 20, 30]
    val = 5
    expected = -1

    # Act
    result = fibonacci_search(arr, val)

    # Assert
    assert result == expected

def test_fibonacci_search_value_larger_than_all():
    """
    FIX: Test the scenario where the search value is larger than the largest element,
    which should lead to the loop terminating and returning -1.
    """
    # Arrange
    arr = [10, 20, 30]
    val = 40
    expected = -1

    # Act
    result = fibonacci_search(arr, val)

    # Assert
    assert result == expected

def test_fibonacci_search_empty_array_value_present():
    """
    FIX: Test the specific doctest case: fibonacci_search([], 1) -> fibonacci_search([], 1)
    The doctest implies that if the array is empty, the subsequent call with a value
    should behave as if it were searching for a value that doesn't exist, but the
    doctest structure is confusing: `>>> fibonacci_search(['a', 'c', 'd'], 'f') >>> fibonacci_search([], 1)`.
    We test the explicit case: searching an empty list for any value.
    """
    # Arrange
    arr = []
    val = 1
    expected = -1

    # Act
    result = fibonacci_search(arr, val)

    # Assert
    assert result == expected

def test_fibonacci_search_with_negative_numbers():
    """
    FIX: Test the behavior with negative numbers, ensuring the logic handles them correctly,
    especially given the doctest: fibonacci_search(list(range(-100, 100, 3)), -97) -> 1.
    """
    # Arrange
    # List: [-97, -94, ..., 0, 3, ...]
    arr = list(range(-100, 100, 3))
    val = -97
    expected = 0 # -97 is at index 0

    # Act
    result = fibonacci_search(arr, val)

    # Assert
    assert result == expected

def test_fibonacci_search_with_negative_numbers_not_found():
    """
    FIX: Test a negative search value that is not present in the array.
    """
    # Arrange
    arr = list(range(-100, 100, 3))
    val = -98
    expected = -1

    # Act
    result = fibonacci_search(arr, val)

    # Assert
    assert result == expected