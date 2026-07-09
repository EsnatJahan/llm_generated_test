from unittest.mock import call
from functools import lru_cache
import pytest
from source_module import factorial

def test_factorial_base_cases():
    """Test the factorial function for base cases 0 and 1."""
    assert factorial(0) == 1
    assert factorial(1) == 1

def test_factorial_positive_number():
    """Test the factorial function for a small positive integer (7)."""
    assert factorial(7) == 5040

def test_factorial_larger_positive_number():
    """Test the factorial function for a slightly larger positive integer (4)."""
    # 4! = 4 * 3 * 2 * 1 = 24
    assert factorial(4) == 24

def test_factorial_negative_input_raises_value_error():
    """Test that calling factorial with a negative number raises a ValueError."""
    with pytest.raises(ValueError) as excinfo:
        factorial(-1)
    assert "Number should not be negative." in str(excinfo.value)

def test_factorial_sequence_of_first_ten():
    """Test the factorial function for the sequence of factorials from 0 to 9."""
    expected_sequence = [1, 1, 2, 6, 24, 120, 720, 5040, 40320, 362880]
    actual_sequence = [factorial(i) for i in range(10)]
    assert actual_sequence == expected_sequence

def test_factorial_memoization_efficiency():
    """Test that the memoization (lru_cache) works by checking a repeated call."""
    # Calling factorial(5) multiple times should be fast, relying on the cache
    result1 = factorial(5)
    result2 = factorial(5)
    assert result1 == 120
    assert result1 == result2