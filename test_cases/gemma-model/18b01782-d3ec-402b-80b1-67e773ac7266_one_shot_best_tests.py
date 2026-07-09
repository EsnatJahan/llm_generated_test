import pytest
from source_module import triangular_number

def test_triangular_number_first_position():
    """Test the triangular number for position 1, which should be 1."""
    assert triangular_number(1) == 1

def test_triangular_number_known_value():
    """Test the triangular number for position 3, which should be 6 based on documentation."""
    assert triangular_number(3) == 6

def test_triangular_number_zero_position():
    """Test the triangular number for position 0, which should be 0 (0 * 1 // 2)."""
    assert triangular_number(0) == 0

def test_triangular_number_positive_position():
    """Test a general positive position, e.g., position 4 (4 * 5 // 2 = 10)."""
    assert triangular_number(4) == 10

def test_triangular_number_larger_position():
    """Test a larger position to ensure the formula holds for larger numbers."""
    # Position 10: 10 * 11 // 2 = 55
    assert triangular_number(10) == 55

def test_triangular_number_negative_position_raises_value_error():
    """Test that calling triangular_number with a negative position raises a ValueError."""
    with pytest.raises(ValueError) as excinfo:
        triangular_number(-1)
    assert "param `position` must be non-negative" in str(excinfo.value)

def test_triangular_number_large_position():
    """Test a reasonably large position."""
    # Position 100: 100 * 101 // 2 = 5050
    assert triangular_number(100) == 5050