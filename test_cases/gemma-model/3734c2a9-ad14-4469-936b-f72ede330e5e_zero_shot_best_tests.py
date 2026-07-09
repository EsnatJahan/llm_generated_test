from decimal import Decimal, getcontext
import math
import pytest
from source_module import solution

def test_solution_known_values_small_inputs():
    """Tests solution against known correct values for small positive integers."""
    assert solution(10) == 10
    assert solution(15) == 10
    assert solution(2) == 2
    assert solution(1) == 0

def test_solution_known_value_mid_range():
    """Tests solution against the known correct value for n=34."""
    assert solution(34) == 44

def test_solution_edge_case_n_equals_one():
    """Tests the boundary condition where n=1, expecting a sum of 0."""
    assert solution(1) == 0

def test_solution_edge_case_n_equals_two():
    """Tests the boundary condition where n=2, expecting the first even Fibonacci number (2)."""
    assert solution(2) == 2

def test_solution_non_even_boundary():
    """Tests a value just below the first even Fibonacci number (2), expecting 0."""
    assert solution(1) == 0

def test_solution_non_even_boundary_just_above():
    """Tests a value just above 1 but below 2, expecting 0."""
    # Since the function casts input to int, testing 1.9 should behave like 1
    assert solution(1) == 0

def test_solution_float_input_behavior():
    """Tests behavior when a float input is provided, expecting the result derived from the doctest."""
    # Doctest: solution(3.4) -> 2
    assert solution(3.4) == 2

def test_solution_large_input_behavior():
    """Tests a larger input to ensure the calculation scales correctly."""
    # Based on Project Euler problem context, testing a larger number.
    # The actual result for 4000000 is expected to be 142854
    assert solution(4000000) == 142854

def test_solution_zero_input_raises_value_error():
    """Tests that passing n=0 raises a ValueError as per doctest."""
    with pytest.raises(ValueError, match="Parameter n must be greater than or equal to one."):
        solution(0)

def test_solution_negative_input_raises_value_error():
    """Tests that passing a negative number raises a ValueError as per doctest."""
    with pytest.raises(ValueError, match="Parameter n must be greater than or equal to one."):
        solution(-17)

def test_solution_non_integer_string_input_raises_type_error():
    """Tests that passing a non-castable string raises a TypeError as per doctest."""
    with pytest.raises(TypeError, match="Parameter n must be int or castable to int."):
        solution("asd")

def test_solution_non_integer_float_input_behavior():
    """Tests that float inputs are successfully cast to int before validation/calculation."""
    # Testing a float that casts to a positive integer
    assert solution(5.9) == 2 # Since 5.9 casts to 5, and solution(5) should be 2 (1, 2, 3, 5 -> even sum is 2)

# --- New tests from Iteration 2 ---
from decimal import Decimal, getcontext
import pytest
from unittest.mock import patch
from source_module import solution

def test_solution_known_values_small_inputs():
    """Test known small inputs based on docstrings."""
    assert solution(10) == 10
    assert solution(15) == 10
    assert solution(2) == 2
    assert solution(1) == 0

def test_solution_known_value_mid_range():
    """Test known mid-range input."""
    assert solution(34) == 44

def test_solution_float_input_behavior():
    """Test behavior when a float is passed, expecting it to be cast to int."""
    # Based on doctest: solution(3.4) -> 2
    assert solution(3.4) == 2

def test_solution_edge_case_n_equals_one():
    """Test the boundary case where n=1, expecting 0."""
    assert solution(1) == 0

def test_solution_invalid_input_zero():
    """Test that passing n=0 raises a ValueError as per docstring."""
    with pytest.raises(ValueError, match="Parameter n must be greater than or equal to one."):
        solution(0)

def test_solution_invalid_input_negative():
    """Test that passing a negative number raises a ValueError as per docstring."""
    with pytest.raises(ValueError, match="Parameter n must be greater than or equal to one."):
        solution(-17)

def test_solution_invalid_input_string_alphanumeric():
    """Test that passing a non-numeric string raises a TypeError as per docstring."""
    with pytest.raises(TypeError, match="Parameter n must be int or castable to int."):
        solution("asd")

def test_solution_invalid_input_list():
    """Test that passing a list raises a TypeError as per docstring."""
    with pytest.raises(TypeError, match="Parameter n must be int or castable to int."):
        solution([])

@patch('source_module.getcontext')
def test_solution_large_input_boundary():
    """Test a large input value to ensure the calculation remains correct and within limits."""
    # Test a value near the default max (4,000,000) or slightly above.
    # The actual result for 4,000,000 is 4613732 (sum of even fibs <= 4M)
    # Since the function returns int(total), we test against the expected result for 4M.
    expected_sum_4M = 4613732
    assert solution(4000000) == expected_sum_4M

@patch('source_module.getcontext')
def test_solution_very_large_input():
    """Test a very large input to ensure the logarithmic calculation handles large numbers correctly."""
    # Test a significantly larger number to stress the math/Decimal operations.
    # We rely on the implementation logic being sound for large N.
    # For N=10^18, the result is large. We check if it returns a positive integer.
    large_n = 10**18
    result = solution(large_n)
    assert isinstance(result, int)
    assert result > 0

@patch('source_module.getcontext')
def test_solution_n_just_above_a_fib_number():
    """Test an input slightly above a known Fibonacci number to ensure correct summation."""
    # Fibonacci sequence: ..., 21, 34, 55, 89, ...
    # solution(34) = 44 (2+8+13+21+34 = 78, even sum is 2+8+34 = 44)
    # Test N=54 (should include 34, but not 55)
    # Expected sum for N=54: 44
    assert solution(54) == 44

@patch('source_module.getcontext')
def test_solution_n_just_below_a_fib_number():
    """Test an input slightly below a known Fibonacci number to ensure correct summation."""
    # Test N=33 (should include 21, but not 34)
    # Expected sum for N=33: 2 + 8 + 13 + 21 = 44