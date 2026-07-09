import pytest
from source_module import perfect

def test_perfect_number_is_true_for_known_perfect_numbers():
    """Test that known perfect numbers return True."""
    assert perfect(6) is True
    assert perfect(28) is True
    assert perfect(496) is True
    assert perfect(8128) is True

def test_perfect_number_is_false_for_non_perfect_numbers():
    """Test that non-perfect numbers return False."""
    assert perfect(27) is False
    assert perfect(12) is False
    assert perfect(29) is False

def test_perfect_number_edge_case_zero():
    """Test the boundary condition for input 0."""
    assert perfect(0) is False

def test_perfect_number_edge_case_negative_number():
    """Test the boundary condition for negative numbers."""
    assert perfect(-1) is False
    assert perfect(-10) is False

def test_perfect_number_non_perfect_positive_integers():
    """Test various positive integers that are not perfect numbers."""
    assert perfect(1) is False  # Divisors sum is 0, 0 != 1
    assert perfect(2) is False  # Divisor sum is 1, 1 != 2
    assert perfect(3) is False  # Divisor sum is 1, 1 != 3
    assert perfect(4) is False  # Divisor sum is 1 + 2 = 3, 3 != 4
    assert perfect(10) is False # Divisors sum is 1 + 2 + 5 = 8, 8 != 10

def test_perfect_number_type_error_float():
    """Test that passing a float raises a ValueError."""
    with pytest.raises(ValueError, match="number must be an integer"):
        perfect(12.34)

def test_perfect_number_type_error_string():
    """Test that passing a string raises a ValueError."""
    with pytest.raises(ValueError, match="number must be an integer"):
        perfect("Hello")