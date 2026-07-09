import pytest
from source_module import hexagonal

def test_hexagonal_positive_integer_normal_case():
    """Test hexagonal calculation for a standard positive integer input."""
    # Test case derived from doctest: hexagonal(4) == 28
    assert hexagonal(4) == 28

def test_hexagonal_positive_integer_larger_case():
    """Test hexagonal calculation for a larger positive integer input."""
    # Test case derived from doctest: hexagonal(11) == 231
    assert hexagonal(11) == 231

def test_hexagonal_positive_integer_boundary_case_small():
    """Test hexagonal calculation for the smallest valid positive integer (1)."""
    # Calculation: 1 * (2*1 - 1) = 1
    assert hexagonal(1) == 1

def test_hexagonal_positive_integer_boundary_case_medium():
    """Test hexagonal calculation for a medium positive integer (2)."""
    # Calculation: 2 * (2*2 - 1) = 2 * 3 = 6
    assert hexagonal(2) == 6

def test_hexagonal_positive_integer_boundary_case_large():
    """Test hexagonal calculation for a larger positive integer (22)."""
    # Test case derived from doctest: hexagonal(22) == 946
    assert hexagonal(22) == 946

def test_hexagonal_invalid_input_zero():
    """Test that hexagonal raises ValueError for input 0, as per documentation."""
    with pytest.raises(ValueError, match="Input must be a positive integer"):
        hexagonal(0)

def test_hexagonal_invalid_input_negative():
    """Test that hexagonal raises ValueError for negative integers, as per documentation."""
    with pytest.raises(ValueError, match="Input must be a positive integer"):
        hexagonal(-1)

def test_hexagonal_invalid_input_float():
    """Test that hexagonal raises TypeError for float inputs, as per documentation."""
    with pytest.raises(TypeError, match="Input value of"):
        hexagonal(11.0)

def test_hexagonal_invalid_input_string():
    """Test that hexagonal raises TypeError for string inputs."""
    with pytest.raises(TypeError, match="Input value of"):
        hexagonal("a")