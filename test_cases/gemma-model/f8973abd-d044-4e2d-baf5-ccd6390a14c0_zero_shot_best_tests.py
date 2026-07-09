from functools import lru_cache
import pytest
from source_module import factorial

def test_factorial_base_cases():
    """Test the factorial function for base cases 0 and 1."""
    assert factorial(0) == 1
    assert factorial(1) == 1

def test_factorial_positive_numbers():
    """Test the factorial function for small positive integers."""
    assert factorial(2) == 2
    assert factorial(3) == 6
    assert factorial(4) == 24

def test_factorial_known_value_7():
    """Test factorial for the value 7, based on doctest."""
    assert factorial(7) == 5040

def test_factorial_larger_number():
    """Test factorial for a slightly larger number."""
    # 5! = 120
    assert factorial(5) == 120

def test_factorial_negative_input_raises_value_error():
    """Test that factorial raises a ValueError for negative numbers."""
    with pytest.raises(ValueError) as excinfo:
        factorial(-1)
    assert "Number should not be negative." in str(excinfo.value)

def test_factorial_sequence_up_to_9():
    """Test the factorial function for the sequence from 0 to 9, based on doctest."""
    expected_sequence = [1, 1, 2, 6, 24, 120, 720, 5040, 40320, 362880]
    actual_sequence = [factorial(i) for i in range(10)]
    assert actual_sequence == expected_sequence