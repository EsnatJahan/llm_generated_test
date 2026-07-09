import pytest
from source_module import factorial, split_and_add, solution

def test_factorial_basic():
    """Test factorial calculation for small positive integers."""
    assert factorial(1) == 1
    assert factorial(2) == 2
    assert factorial(3) == 6
    assert factorial(5) == 120

def test_factorial_edge_case_one():
    """Test factorial for the boundary case n=1."""
    assert factorial(1) == 1

def test_factorial_larger_number():
    """Test factorial calculation for a slightly larger number."""
    # 7! = 5040
    assert factorial(7) == 5040

def test_factorial_zero_input_behavior():
    """Test factorial behavior for input 0 (should return 1 based on loop range(1, 1) being empty)."""
    # Based on the implementation: range(1, 0 + 1) is range(1, 1), loop doesn't run, fact remains 1.
    assert factorial(0) == 1

def test_split_and_add_positive_number():
    """Test split_and_add with a number containing multiple digits."""
    # 123 -> 1 + 2 + 3 = 6
    assert split_and_add(123) == 6

def test_split_and_add_single_digit():
    """Test split_and_add with a single digit number."""
    # 7 -> 7
    assert split_and_add(7) == 7

def test_split_and_add_zero_input():
    """Test split_and_add with input 0."""
    # 0 -> 0
    assert split_and_add(0) == 0

def test_split_and_add_large_number():
    """Test split_and_add with a larger number."""
    # 98765 -> 9 + 8 + 7 + 6 + 5 = 35
    assert split_and_add(98765) == 35

def test_solution_known_values():
    """Test solution function against known correct values from documentation."""
    assert solution(100) == 648
    assert solution(50) == 216
    assert solution(10) == 27
    assert solution(5) == 3
    assert solution(3) == 6
    assert solution(2) == 2
    assert solution(1) == 1

def test_solution_small_inputs():
    """Test solution function with small inputs not explicitly listed above."""
    # Test solution(4): 4! = 24. Sum of digits = 2 + 4 = 6
    assert solution(4) == 6
    # Test solution(6): 6! = 720. Sum of digits = 7 + 2 + 0 = 9
    assert solution(6) == 9

def test_solution_input_boundary_case_one():
    """Test solution function for the boundary case n=1."""
    assert solution(1) == 1

def test_solution_input_zero():
    """Test solution function for input 0 (0! = 1. Sum of digits = 1)."""
    assert solution(0) == 1