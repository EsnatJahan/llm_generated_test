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

def test_signum_negative_large_number():
    """Tests signum with a large negative number."""
    assert signum(-1000) == -1

def test_signum_positive_large_number():
    """Tests signum with a large positive number."""
    assert signum(1000) == 1

def test_signum_boundary_negative_zero():
    """Tests signum with a very small negative number close to zero."""
    assert signum(-1e-10) == -1

def test_signum_boundary_positive_zero():
    """Tests signum with a very small positive number close to zero."""
    assert signum(1e-10) == 1

def test_signum_string_input_raises_type_error():
    """Tests that passing a string raises a TypeError due to comparison."""
    with pytest.raises(TypeError) as excinfo:
        signum("Hello")
    # Check if the error message is related to comparison, as per doctest
    assert "'<' not supported between instances of 'str' and 'int'" in str(excinfo.value)

def test_signum_list_input_raises_type_error():
    """Tests that passing a list raises a TypeError due to comparison."""
    with pytest.raises(TypeError) as excinfo:
        signum([])
    # Check if the error message is related to comparison, as per doctest
    assert "'<' not supported between instances of 'list' and 'int'" in str(excinfo.value)