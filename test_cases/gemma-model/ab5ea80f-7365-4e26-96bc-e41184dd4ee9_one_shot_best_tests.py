import pytest
from source_module import hexagonal

def test_hexagonal_normal_case_4():
    """Test hexagonal number calculation for n=4, expecting 28 based on doctest."""
    assert hexagonal(4) == 28

def test_hexagonal_normal_case_11():
    """Test hexagonal number calculation for n=11, expecting 231 based on doctest."""
    assert hexagonal(11) == 231

def test_hexagonal_normal_case_22():
    """Test hexagonal number calculation for n=22, expecting 946 based on doctest."""
    assert hexagonal(22) == 946

def test_hexagonal_boundary_case_one():
    """Test the smallest valid positive integer input, n=1."""
    # Calculation: 1 * (2*1 - 1) = 1
    assert hexagonal(1) == 1

def test_hexagonal_boundary_case_zero_raises_value_error():
    """Test that hexagonal(0) raises a ValueError as per doctest."""
    with pytest.raises(ValueError, match="Input must be a positive integer"):
        hexagonal(0)

def test_hexagonal_negative_input_raises_value_error():
    """Test that negative input raises a ValueError as per doctest."""
    with pytest.raises(ValueError, match="Input must be a positive integer"):
        hexagonal(-1)

def test_hexagonal_float_input_raises_type_error():
    """Test that float input raises a TypeError as per doctest."""
    with pytest.raises(TypeError, match="Input value of"):
        hexagonal(11.0)
    with pytest.raises(TypeError):
        hexagonal(5.5)