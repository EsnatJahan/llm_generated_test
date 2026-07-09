import pytest
from source_module import hexagonal_numbers

def test_hexagonal_numbers_standard_case_ten():
    """
    Tests hexagonal_numbers with a standard length of 10, verifying against the documented result.
    """
    expected = [0, 1, 6, 15, 28, 45, 66, 91, 120, 153]
    result = hexagonal_numbers(10)
    assert result == expected

def test_hexagonal_numbers_standard_case_five():
    """
    Tests hexagonal_numbers with a standard length of 5, verifying against the documented result.
    """
    expected = [0, 1, 6, 15, 28]
    result = hexagonal_numbers(5)
    assert result == expected

def test_hexagonal_numbers_edge_case_zero_length_raises_value_error():
    """
    Tests that calling hexagonal_numbers with length 0 raises a ValueError,
    as specified in the doctest.
    """
    with pytest.raises(ValueError) as excinfo:
        hexagonal_numbers(0)
    assert "Length must be a positive integer." in str(excinfo.value)

def test_hexagonal_numbers_edge_case_negative_length_raises_value_error():
    """
    Tests that calling hexagonal_numbers with a negative length raises a ValueError.
    """
    with pytest.raises(ValueError) as excinfo:
        hexagonal_numbers(-5)
    assert "Length must be a positive integer." in str(excinfo.value)

def test_hexagonal_numbers_type_error_float_length_raises_value_error():
    """
    Tests that calling hexagonal_numbers with a non-integer type (float) raises a ValueError.
    """
    with pytest.raises(ValueError) as excinfo:
        hexagonal_numbers(5.5)
    assert "Length must be a positive integer." in str(excinfo.value)

def test_hexagonal_numbers_boundary_case_length_one():
    """
    Tests the boundary case where length is 1.
    h_0 = 0 * (2*0 - 1) = 0
    """
    expected = [0]
    result = hexagonal_numbers(1)
    assert result == expected

def test_hexagonal_numbers_boundary_case_length_two():
    """
    Tests the boundary case where length is 2.
    h_0 = 0
    h_1 = 1 * (2*1 - 1) = 1
    """
    expected = [0, 1]
    result = hexagonal_numbers(2)
    assert result == expected