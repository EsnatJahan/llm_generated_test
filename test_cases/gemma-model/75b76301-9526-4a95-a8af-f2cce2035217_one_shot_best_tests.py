import pytest
from source_module import climb_stairs

def test_climb_stairs_base_case_one_step():
    """Test the base case where the number of steps is 1."""
    assert climb_stairs(1) == 1

def test_climb_stairs_known_value_three_steps():
    """Test the known correct value for 3 steps."""
    assert climb_stairs(3) == 3

def test_climb_stairs_two_steps():
    """Test the case for 2 steps (1+1 or 2)."""
    # Expected: 2 ways (1+1, 2)
    assert climb_stairs(2) == 2

def test_climb_stairs_four_steps():
    """Test a slightly larger case (4 steps: 1+1+1+1, 1+1+2, 1+2+1, 2+1+1, 2+2)."""
    # Expected: 5 ways
    assert climb_stairs(4) == 5

def test_climb_stairs_five_steps():
    """Test a case for 5 steps."""
    # Expected: 8 ways (Fibonacci sequence: F(n+1))
    assert climb_stairs(5) == 8

def test_climb_stairs_larger_number():
    """Test a larger input to ensure the iterative logic holds."""
    # For N=10, the result should be F(11) = 89
    assert climb_stairs(10) == 89

def test_climb_stairs_input_type_validation_negative():
    """Test that a negative input raises AssertionError as per doctest."""
    with pytest.raises(AssertionError) as excinfo:
        climb_stairs(-7)
    assert "number_of_steps needs to be positive integer" in str(excinfo.value)

def test_climb_stairs_input_type_validation_zero():
    """Test that zero input raises AssertionError as per logic (number_of_steps > 0)."""
    with pytest.raises(AssertionError) as excinfo:
        climb_stairs(0)
    assert "number_of_steps needs to be positive integer" in str(excinfo.value)

def test_climb_stairs_input_type_validation_float():
    """Test that float input raises AssertionError because it fails isinstance check."""
    with pytest.raises(AssertionError) as excinfo:
        climb_stairs(3.5)
    assert "number_of_steps needs to be positive integer" in str(excinfo.value)

def test_climb_stairs_input_type_validation_string():
    """Test that string input raises AssertionError because it fails isinstance check."""
    with pytest.raises(AssertionError) as excinfo:
        climb_stairs("3")
    assert "number_of_steps needs to be positive integer" in str(excinfo.value)