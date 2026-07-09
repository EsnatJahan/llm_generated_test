from __future__ import annotations
import pytest
from source_module import min_steps_to_one

def test_min_steps_to_one_example_1():
    """Test case for n = 10, expected result is 3 based on documentation."""
    assert min_steps_to_one(10) == 3

def test_min_steps_to_one_example_2():
    """Test case for n = 15, expected result is 4 based on documentation."""
    assert min_steps_to_one(15) == 4

def test_min_steps_to_one_example_3():
    """Test case for n = 6, expected result is 2 based on documentation."""
    assert min_steps_to_one(6) == 2

def test_min_steps_to_one_base_case_one():
    """Test the base case where n = 1, expected result is 0 steps."""
    assert min_steps_to_one(1) == 0

def test_min_steps_to_one_small_number_two():
    """Test a small number like n = 2. Steps: 2 -> 1 (1 step)."""
    # 2 -> 1 (1 step)
    assert min_steps_to_one(2) == 1

def test_min_steps_to_one_prime_number():
    """Test a prime number like n = 7. Steps: 7 -> 6 -> 2 -> 1 (3 steps) or 7 -> 6 -> 3 -> 1 (3 steps)."""
    # 7 -> 6 (1) -> 2 (1) -> 1 (1) = 3 steps
    assert min_steps_to_one(7) == 3

def test_min_steps_to_one_power_of_two():
    """Test a power of two, e.g., n = 8. Steps: 8 -> 4 -> 2 -> 1 (3 steps)."""
    # 8 -> 4 (1) -> 2 (1) -> 1 (1) = 3 steps
    assert min_steps_to_one(8) == 3

def test_min_steps_to_one_power_of_three():
    """Test a power of three, e.g., n = 9. Steps: 9 -> 3 -> 1 (2 steps)."""
    # 9 -> 3 (1) -> 1 (1) = 2 steps
    assert min_steps_to_one(9) == 2

def test_min_steps_to_one_number_with_many_decrements():
    """Test a number where decrementing is the dominant path, e.g., n = 5. Steps: 5 -> 4 -> 2 -> 1 (3 steps)."""
    # 5 -> 4 (1) -> 2 (1) -> 1 (1) = 3 steps
    assert min_steps_to_one(5) == 3

def test_min_steps_to_one_number_with_multiple_options():
    """Test a number like n = 12. Options: 12/3=4, 12/2=6, 12-1=11. Optimal path should be 12 -> 4 or 12 -> 6."""
    # 12 -> 4 (1) -> 2 (1) -> 1 (1) = 3 steps
    assert min_steps_to_one(12) == 3

def test_min_steps_to_one_large_number():
    """Test a moderately larger number to ensure tabulation works correctly, e.g., n = 20."""
    # 20 -> 10 (1) -> 9 (1) -> 3 (1) -> 1 (1) = 4 steps
    assert min_steps_to_one(20) == 4

def test_min_steps_to_one_edge_case_zero_raises_value_error():
    """Test that inputting 0 raises a ValueError as per the implementation."""
    with pytest.raises(ValueError) as excinfo:
        min_steps_to_one(0)
    assert "n must be greater than 0" in str(excinfo.value)