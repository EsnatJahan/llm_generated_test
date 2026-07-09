import pytest
from source_module import perfect

def test_perfect_number_six():
    """Test case for the smallest perfect number, 6."""
    assert perfect(6) is True

def test_perfect_number_twenty_eight():
    """Test case for the second perfect number, 28."""
    assert perfect(28) is True

def test_perfect_number_four_nine_six():
    """Test case for the third perfect number, 496."""
    assert perfect(496) is True

def test_perfect_number_eight_one_two_eight():
    """Test case for the fourth perfect number, 8128."""
    assert perfect(8128) is True

def test_perfect_number_not_perfect_odd():
    """Test case for an odd number that is not perfect (27)."""
    assert perfect(27) is False

def test_perfect_number_not_perfect_abundant():
    """Test case for a number that is abundant but not perfect (12)."""
    assert perfect(12) is False

def test_perfect_number_not_perfect_prime():
    """Test case for a prime number (29)."""
    assert perfect(29) is False

def test_perfect_number_zero():
    """Test case for the edge case number 0."""
    assert perfect(0) is False

def test_perfect_number_negative():
    """Test case for a negative number (-1)."""
    assert perfect(-1) is False

def test_perfect_number_non_integer_float():
    """Test case to ensure ValueError is raised for float input."""
    with pytest.raises(ValueError, match="number must be an integer"):
        perfect(12.34)

def test_perfect_number_non_integer_string():
    """Test case to ensure ValueError is raised for string input."""
    with pytest.raises(ValueError, match="number must be an integer"):
        perfect("Hello")