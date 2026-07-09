import pytest
from source_module import triangular_number

def test_triangular_number_positive_small_input():
    """Test triangular_number with a small positive integer input (position=1)."""
    assert triangular_number(1) == 1

def test_triangular_number_positive_input_known_value():
    """Test triangular_number with a known positive input (position=3)."""
    assert triangular_number(3) == 6

def test_triangular_number_positive_input_medium():
    """Test triangular_number with a medium positive integer input (position=5)."""
    # Formula: 5 * (5 + 1) // 2 = 5 * 6 // 2 = 30 // 2 = 15
    assert triangular_number(5) == 15

def test_triangular_number_edge_case_zero():
    """Test triangular_number with the boundary case position=0."""
    # Formula: 0 * (0 + 1) // 2 = 0
    assert triangular_number(0) == 0

def test_triangular_number_larger_input():
    """Test triangular_number with a larger positive integer input (position=10)."""
    # Formula: 10 * (10 + 1) // 2 = 10 * 11 // 2 = 110 // 2 = 55
    assert triangular_number(10) == 55

def test_triangular_number_negative_input_raises_value_error():
    """Test that triangular_number raises a ValueError when the position is negative."""
    with pytest.raises(ValueError) as excinfo:
        triangular_number(-1)
    assert "param `position` must be non-negative" in str(excinfo.value)

def test_triangular_number_negative_input_raises_value_error_large():
    """Test that triangular_number raises a ValueError for a significantly negative input."""
    with pytest.raises(ValueError):
        triangular_number(-100)