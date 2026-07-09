import pytest
from source_module import factorial, split_and_add, solution

def test_factorial_base_case_zero():
    """Test factorial of 0, which should be 1 based on standard definition (though loop starts at 1)."""
    # Based on the implementation: range(1, 0 + 1) is range(1, 1), loop doesn't run, fact remains 1.
    assert factorial(0) == 1

def test_factorial_small_numbers():
    """Test factorial for small positive integers."""
    assert factorial(1) == 1
    assert factorial(2) == 2
    assert factorial(3) == 6
    assert factorial(5) == 120

def test_factorial_larger_number():
    """Test factorial for a slightly larger number."""
    # 10! = 3628800
    assert factorial(10) == 3628800

def test_factorial_edge_case_negative_input():
    """Test factorial with a negative number. The implementation will return 1."""
    # range(1, -5 + 1) is range(1, -4), loop doesn't run, fact remains 1.
    assert factorial(-5) == 1

def test_split_and_add_positive_number():
    """Test split_and_add with a number containing multiple digits."""
    # 123 -> 1 + 2 + 3 = 6
    assert split_and_add(123) == 6

def test_split_and_add_single_digit():
    """Test split_and_add with a single digit number."""
    # 7 -> 7
    assert split_and_add(7) == 7

def test_split_and_add_zero():
    """Test split_and_add with 0."""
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

def test_solution_another_case():
    """Test solution function with another input to ensure general logic holds."""
    # Test solution(4)
    # 4! = 24. Sum of digits in 24 is 2 + 4 = 6.
    assert solution(4) == 6