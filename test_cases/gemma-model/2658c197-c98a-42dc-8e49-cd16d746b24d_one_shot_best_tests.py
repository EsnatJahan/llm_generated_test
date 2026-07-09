import pytest
from source_module import signum

def test_signum_negative_integer():
    """Tests signum with a negative integer."""
    assert signum(-10) == -1

def test_signum_positive_integer():
    """Tests signum with a positive integer."""
    assert signum(10) == 1

def test_signum_zero():
    """Tests signum with zero."""
    assert signum(0) == 0

def test_signum_negative_float():
    """Tests signum with a negative float."""
    assert signum(-20.5) == -1

def test_signum_positive_float():
    """Tests signum with a positive float."""
    assert signum(20.5) == 1

def test_signum_small_negative_float():
    """Tests signum with a very small negative float."""
    assert signum(-1e-6) == -1

def test_signum_small_positive_float():
    """Tests signum with a very small positive float."""
    assert signum(1e-6) == 1

def test_signum_boundary_case_zero():
    """Tests the boundary condition at zero."""
    assert signum(0.0) == 0

def test_signum_large_positive_number():
    """Tests signum with a large positive number."""
    assert signum(1000000.0) == 1

def test_signum_large_negative_number():
    """Tests signum with a large negative number."""
    assert signum(-1000000.0) == -1

def test_signum_float_near_zero_positive():
    """Tests a positive float very close to zero."""
    assert signum(1e-10) == 1

def test_signum_float_near_zero_negative():
    """Tests a negative float very close to zero."""
    assert signum(-1e-10) == -1

def test_signum_type_error_string():
    """
    Tests behavior when a string is passed.
    Based on the docstring, this should raise a TypeError because comparison (< 0)
    is attempted between float and str.
    """
    with pytest.raises(TypeError):
        signum("Hello")

def test_signum_type_error_list():
    """
    Tests behavior when a list is passed.
    Based on the docstring, this should raise a TypeError because comparison (< 0)
    is attempted between float and list.
    """
    with pytest.raises(TypeError):
        signum([])