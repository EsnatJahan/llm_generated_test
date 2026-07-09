import pytest
from source_module import recursive_lucas_number, dynamic_lucas_number

def test_recursive_lucas_number_base_cases():
    """Tests the base cases for recursive_lucas_number (n=0 and n=1)."""
    assert recursive_lucas_number(0) == 2
    assert recursive_lucas_number(1) == 1

def test_recursive_lucas_number_known_values():
    """Tests recursive_lucas_number against known values from documentation."""
    assert recursive_lucas_number(20) == 15127
    assert recursive_lucas_number(25) == 167761

def test_recursive_lucas_number_positive_input():
    """Tests recursive_lucas_number with a small positive integer."""
    # L(2) = L(1) + L(0) = 1 + 2 = 3
    assert recursive_lucas_number(2) == 3

def test_recursive_lucas_number_negative_input_raises_type_error():
    """Tests that recursive_lucas_number raises TypeError for non-integer input."""
    with pytest.raises(TypeError) as excinfo:
        recursive_lucas_number(-1.5)
    assert "recursive_lucas_number accepts only integer arguments." in str(excinfo.value)

def test_dynamic_lucas_number_base_cases():
    """Tests the base cases for dynamic_lucas_number (n=0 and n=1)."""
    assert dynamic_lucas_number(0) == 2
    assert dynamic_lucas_number(1) == 1

def test_dynamic_lucas_number_known_values():
    """Tests dynamic_lucas_number against known values from documentation."""
    assert dynamic_lucas_number(20) == 15127
    assert dynamic_lucas_number(25) == 167761

def test_dynamic_lucas_number_positive_input():
    """Tests dynamic_lucas_number with a small positive integer."""
    # L(2) = 3. Dynamic calculation: a=2, b=1. Loop 2 times: (a,b) -> (1, 3) -> (3, 4). Returns a=3.
    assert dynamic_lucas_number(2) == 3

def test_dynamic_lucas_number_negative_input_raises_type_error():
    """Tests that dynamic_lucas_number raises TypeError for non-integer input."""
    with pytest.raises(TypeError) as excinfo:
        dynamic_lucas_number(-1.5)
    assert "dynamic_lucas_number accepts only integer arguments." in str(excinfo.value)