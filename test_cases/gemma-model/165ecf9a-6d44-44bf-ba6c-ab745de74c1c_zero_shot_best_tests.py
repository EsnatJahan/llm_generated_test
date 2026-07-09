import pytest
from source_module import recursive_lucas_number, dynamic_lucas_number

def test_recursive_lucas_number_base_cases():
    """Test recursive_lucas_number for base cases n=0 and n=1."""
    assert recursive_lucas_number(0) == 2
    assert recursive_lucas_number(1) == 1

def test_recursive_lucas_number_known_values():
    """Test recursive_lucas_number against known values from documentation."""
    assert recursive_lucas_number(20) == 15127
    assert recursive_lucas_number(25) == 167761

def test_recursive_lucas_number_negative_input_type_raises_error():
    """Test that recursive_lucas_number raises TypeError for non-integer input."""
    with pytest.raises(TypeError, match="recursive_lucas_number accepts only integer arguments."):
        recursive_lucas_number(-1.5)
    with pytest.raises(TypeError, match="recursive_lucas_number accepts only integer arguments."):
        recursive_lucas_number("a")

def test_dynamic_lucas_number_base_cases():
    """Test dynamic_lucas_number for base cases n=0 and n=1."""
    assert dynamic_lucas_number(0) == 2
    assert dynamic_lucas_number(1) == 1

def test_dynamic_lucas_number_known_values():
    """Test dynamic_lucas_number against known values from documentation."""
    assert dynamic_lucas_number(20) == 15127
    assert dynamic_lucas_number(25) == 167761

def test_dynamic_lucas_number_negative_input_type_raises_error():
    """Test that dynamic_lucas_number raises TypeError for non-integer input."""
    with pytest.raises(TypeError, match="dynamic_lucas_number accepts only integer arguments."):
        dynamic_lucas_number(-1.5)
    with pytest.raises(TypeError, match="dynamic_lucas_number accepts only integer arguments."):
        dynamic_lucas_number("a")