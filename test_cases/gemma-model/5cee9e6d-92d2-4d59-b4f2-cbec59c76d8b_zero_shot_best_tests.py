import pytest
from source_module import mux

def test_mux_select_to_input0():
    """Test case where select is 0, expecting input0 to be returned."""
    assert mux(0, 1, 0) == 0
    assert mux(1, 0, 0) == 1

def test_mux_select_to_input1():
    """Test case where select is 1, expecting input1 to be returned."""
    assert mux(0, 1, 1) == 1
    assert mux(1, 0, 1) == 0

def test_mux_boundary_case_zero_inputs():
    """Test case where both inputs are 0."""
    assert mux(0, 0, 0) == 0
    assert mux(0, 0, 1) == 0

def test_mux_boundary_case_one_inputs():
    """Test case where both inputs are 1."""
    assert mux(1, 1, 0) == 1
    assert mux(1, 1, 1) == 1

def test_mux_invalid_input_negative():
    """Test case where an input is negative, expecting ValueError."""
    with pytest.raises(ValueError, match="Inputs and select signal must be 0 or 1"):
        mux(0, -1, 0)

def test_mux_invalid_input_greater_than_one():
    """Test case where an input is greater than 1, expecting ValueError."""
    with pytest.raises(ValueError, match="Inputs and select signal must be 0 or 1"):
        mux(2, 1, 0)

def test_mux_invalid_select_float():
    """Test case where select signal is a float, expecting ValueError."""
    with pytest.raises(ValueError, match="Inputs and select signal must be 0 or 1"):
        mux(0, 1, 1.1)

def test_mux_invalid_select_negative():
    """Test case where select signal is negative, expecting ValueError."""
    with pytest.raises(ValueError, match="Inputs and select signal must be 0 or 1"):
        mux(0, 1, -1)