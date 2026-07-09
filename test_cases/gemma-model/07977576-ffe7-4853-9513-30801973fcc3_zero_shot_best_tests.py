import math
import pytest
from source_module import is_prime, solution

def test_is_prime_known_primes():
    """Tests is_prime with known small prime numbers."""
    assert is_prime(2) is True
    assert is_prime(3) is True
    assert is_prime(5) is True
    assert is_prime(7) is True
    assert is_prime(13) is True

def test_is_prime_known_non_primes():
    """Tests is_prime with known non-prime numbers."""
    assert is_prime(4) is False  # Even number
    assert is_prime(6) is False  # Multiple of 2 and 3
    assert is_prime(9) is False  # Multiple of 3
    assert is_prime(27) is False # Known non-prime
    assert is_prime(1) is False  # Known non-prime
    assert is_prime(0) is False  # Known non-prime
    assert is_prime(-5) is False # Negative number

def test_is_prime_boundary_conditions():
    """Tests is_prime for boundary conditions like 0, 1, 2, 3, and a larger prime."""
    assert is_prime(0) is False
    assert is_prime(1) is False
    assert is_prime(2) is True
    assert is_prime(3) is True
    assert is_prime(4) is False
    assert is_prime(2999) is True # Known large prime

def test_solution_known_values():
    """Tests solution with values provided in the docstrings."""
    assert solution(6) == 13
    assert solution(1) == 2
    assert solution(3) == 5
    assert solution(20) == 71
    assert solution(50) == 229
    assert solution(100) == 541

def test_solution_float_input():
    """Tests solution with a float input that should be cast to int (3.4 -> 5)."""
    # Based on doctest: solution(3.4) -> 5
    assert solution(3.4) == 5

def test_solution_edge_case_zero():
    """Tests solution with n=0, expecting ValueError."""
    with pytest.raises(ValueError, match="Parameter nth must be greater than or equal to one."):
        solution(0)

def test_solution_edge_case_negative():
    """Tests solution with negative input, expecting ValueError."""
    with pytest.raises(ValueError, match="Parameter nth must be greater than or equal to one."):
        solution(-17)

def test_solution_type_error_non_integer_string():
    """Tests solution with a non-integer string input, expecting TypeError."""
    with pytest.raises(TypeError, match="Parameter nth must be int or castable to int."):
        solution("asd")

def test_solution_type_error_list_input():
    """Tests solution with a list input, expecting TypeError."""
    with pytest.raises(TypeError, match="Parameter nth must be int or castable to int."):
        solution([])