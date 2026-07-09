import pytest
from source_module import climb_stairs

def test_climb_stairs_case_one():
    """Test the base case where the number of steps is 1."""
    assert climb_stairs(1) == 1

def test_climb_stairs_case_two():
    """Test the case for 2 steps (1+1 or 2). Expected result is 2."""
    # Logic trace: number_of_steps=2. Loop runs once (range(1)).
    # previous=1, current=1.
    # Iteration 1: current = 1+1 = 2, previous = 1.
    # Returns current = 2.
    assert climb_stairs(2) == 2

def test_climb_stairs_case_three():
    """Test the case for 3 steps. Expected result is 3 (1+1+1, 1+2, 2+1)."""
    # Known correct value from doctest: climb_stairs(3) == 3
    assert climb_stairs(3) == 3

def test_climb_stairs_case_four():
    """Test the case for 4 steps. Expected result is 5 (1+1+1+1, 1+1+2, 1+2+1, 2+1+1, 2+2)."""
    # Logic trace: number_of_steps=4. Loop runs 3 times (range(3)).
    # Start: previous=1, current=1
    # Iteration 1: current=2, previous=1
    # Iteration 2: current=3, previous=2
    # Iteration 3: current=5, previous=3
    # Returns current = 5.
    assert climb_stairs(4) == 5

def test_climb_stairs_larger_number():
    """Test a larger number of steps to ensure the iterative logic holds."""
    # For N=5, expected result is 8. (Fibonacci sequence offset)
    # N=1 -> 1
    # N=2 -> 2
    # N=3 -> 3
    # N=4 -> 5
    # N=5 -> 8
    assert climb_stairs(5) == 8

def test_climb_stairs_negative_input_raises_assertion_error():
    """Test that providing a negative number of steps raises an AssertionError."""
    with pytest.raises(AssertionError) as excinfo:
        climb_stairs(-7)
    assert "number_of_steps needs to be positive integer, your input -7" in str(excinfo.value)

def test_climb_stairs_zero_input_raises_assertion_error():
    """Test that providing zero steps raises an AssertionError as it must be positive."""
    with pytest.raises(AssertionError) as excinfo:
        climb_stairs(0)
    assert "number_of_steps needs to be positive integer, your input 0" in str(excinfo.value)

def test_climb_stairs_non_integer_input_raises_assertion_error():
    """Test that providing a non-integer input raises an AssertionError."""
    with pytest.raises(AssertionError) as excinfo:
        climb_stairs(3.5)
    assert "number_of_steps needs to be positive integer, your input 3.5" in str(excinfo.value)