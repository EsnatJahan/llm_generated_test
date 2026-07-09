import pytest
from source_module import perfect

def test_perfect_number_6():
    """Test case for the smallest perfect number, 6."""
    assert perfect(6) is True

def test_perfect_number_28():
    """Test case for the second perfect number, 28."""
    assert perfect(28) is True

def test_perfect_number_496():
    """Test case for the third perfect number, 496."""
    assert perfect(496) is True

def test_perfect_number_8128():
    """Test case for the fourth perfect number, 8128."""
    assert perfect(8128) is True

def test_perfect_number_large():
    """Test case for a large known perfect number."""
    assert perfect(33550336) is True

def test_perfect_number_just_above_large():
    """Test case for a number just above a large perfect number."""
    assert perfect(33550337) is False

def test_perfect_number_non_perfect_odd():
    """Test case for an odd non-perfect number (27)."""
    assert perfect(27) is False

def test_perfect_number_non_perfect_even():
    """Test case for an even non-perfect number (12)."""
    assert perfect(12) is False

def test_perfect_number_non_perfect_prime():
    """Test case for a prime number (29)."""
    assert perfect(29) is False

def test_perfect_number_one_edge_case():
    """Test case for the edge case number 1."""
    assert perfect(1) is False

def test_perfect_number_zero_edge_case():
    """Test case for the edge case number 0."""
    assert perfect(0) is False

def test_perfect_number_negative_edge_case():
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