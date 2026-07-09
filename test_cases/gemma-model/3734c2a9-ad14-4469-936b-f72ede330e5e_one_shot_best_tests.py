import math
import pytest
from source_module import solution
from decimal import Decimal

def test_solution_known_values_small():
    """Tests solution against known correct values for small inputs."""
    assert solution(10) == 10
    assert solution(15) == 10
    assert solution(2) == 2
    assert solution(1) == 0
    assert solution(34) == 44

def test_solution_edge_case_zero():
    """Tests solution behavior for n=0, expecting a ValueError."""
    with pytest.raises(ValueError, match="Parameter n must be greater than or equal to one."):
        solution(0)

def test_solution_edge_case_negative():
    """Tests solution behavior for negative n, expecting a ValueError."""
    with pytest.raises(ValueError, match="Parameter n must be greater than or equal to one."):
        solution(-17)

def test_solution_boundary_case_one():
    """Tests solution for the boundary case n=1."""
    assert solution(1) == 0

def test_solution_float_input_boundary():
    """Tests solution with a float input (3.4), expecting the known result."""
    # Based on doctest: solution(3.4) -> 2
    assert solution(3.4) == 2

def test_solution_large_limit_default():
    """Tests solution with the default limit (4000000)."""
    # This tests the behavior when n is large, relying on the implementation logic.
    # Since the exact result for 4000000 is not provided, we test against a known large value
    # or rely on the implementation's correctness for large inputs.
    # For Project Euler Problem 2, the expected answer for 4,000,000 is 4613732.
    assert solution(4000000) == 4613732

def test_solution_large_input():
    """Tests solution with a significantly larger input to ensure scaling works."""
    # Test a value well within the limit but large enough to test the formula.
    # Fibonacci sequence terms: 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, ...
    # Even terms: 2, 8, 34, 144, ...
    # Sum up to 100: 2 + 8 + 34 = 44.
    assert solution(100) == 44

def test_solution_non_integer_string_input():
    """Tests solution with a string input that cannot be cast to int, expecting TypeError."""
    with pytest.raises(TypeError, match="Parameter n must be int or castable to int."):
        solution("asd")

def test_solution_non_numeric_input():
    """Tests solution with a non-numeric input that cannot be cast to int, expecting TypeError."""
    with pytest.raises(TypeError, match="Parameter n must be int or castable to int."):
        solution([])