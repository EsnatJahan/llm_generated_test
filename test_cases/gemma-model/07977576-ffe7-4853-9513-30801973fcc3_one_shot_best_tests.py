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
    assert is_prime(1) is False  # Edge case 1
    assert is_prime(0) is False  # Edge case 0
    assert is_prime(-5) is False # Negative number (handled by initial checks)

def test_is_prime_large_prime():
    """Tests is_prime with a known large prime number."""
    assert is_prime(2999) is True

def test_is_prime_large_composite():
    """Tests is_prime with a large composite number."""
    # 2999 * 2 = 5998
    assert is_prime(5998) is False

def test_solution_known_values():
    """Tests solution with known results from documentation."""
    assert solution(6) == 13
    assert solution(1) == 2
    assert solution(3) == 5
    assert solution(20) == 71
    assert solution(50) == 229
    assert solution(100) == 541

def test_solution_edge_case_nth_one():
    """Tests solution for the first prime (n=1)."""
    assert solution(1) == 2

def test_solution_edge_case_nth_zero_raises_value_error():
    """Tests that solution raises ValueError for n=0."""
    with pytest.raises(ValueError, match="Parameter nth must be greater than or equal to one."):
        solution(0)

def test_solution_edge_case_nth_negative_raises_value_error():
    """Tests that solution raises ValueError for negative n."""
    with pytest.raises(ValueError, match="Parameter nth must be greater than or equal to one."):
        solution(-17)

def test_solution_type_error_non_integer_string():
    """Tests that solution raises TypeError for non-integer string input."""
    with pytest.raises(TypeError, match="Parameter nth must be int or castable to int."):
        solution("asd")

def test_solution_type_error_float_input():
    """Tests that solution correctly handles float input by casting to int (as per doctest)."""
    # Doctest: >>> solution(3.4) -> 5
    assert solution(3.4) == 5

def test_solution_large_nth_value():
    """Tests solution with a moderately large nth value."""
    # Testing a value not explicitly listed but within reasonable bounds
    # The 10001st prime is the problem goal, testing a smaller large number.
    # We rely on the implementation logic being correct for larger inputs.
    # For safety, we test a value that should be computable.
    # The 10000th prime is 104729.
    assert solution(10000) == 104729