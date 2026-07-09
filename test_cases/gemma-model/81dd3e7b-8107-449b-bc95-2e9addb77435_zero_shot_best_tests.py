import math
import pytest
from source_module import is_prime, solution

def test_is_prime_edge_cases():
    """Tests is_prime function for boundary conditions 0, 1, 2, 3."""
    assert is_prime(0) is False
    assert is_prime(1) is False
    assert is_prime(2) is True
    assert is_prime(3) is True

def test_is_prime_small_numbers():
    """Tests is_prime function for small composite and prime numbers."""
    assert is_prime(4) is False  # Even
    assert is_prime(5) is True
    assert is_prime(9) is False  # Multiple of 3
    assert is_prime(25) is False # Multiple of 5
    assert is_prime(27) is False # Multiple of 3
    assert is_prime(87) is False # 3 * 29

def test_is_prime_larger_numbers():
    """Tests is_prime function with larger known prime and composite numbers."""
    # Known primes from docstring
    assert is_prime(563) is True
    assert is_prime(2999) is True
    # Known composite from docstring
    assert is_prime(67483) is False

def test_is_prime_boundary_conditions():
    """Tests is_prime function for numbers near the sqrt limit or multiples of 6k +/- 1."""
    # Test a number that should be prime (e.g., 7)
    assert is_prime(7) is True
    # Test a number that should be composite (e.g., 15)
    assert is_prime(15) is False

def test_solution_known_values():
    """Tests solution function against known correct values from documentation."""
    assert solution(.5) == 11
    assert solution(.2) == 309
    assert solution(.111) == 11317

def test_solution_ratio_boundary_low():
    """Tests solution function with a very low ratio, expecting a large side length."""
    # Test a ratio lower than the smallest documented one (.111)
    # Since the function stops when ratio is *first* fallen below, we test slightly lower.
    # We expect the result to be >= 11317 if the logic holds.
    assert solution(0.001) >= 11317

def test_solution_ratio_boundary_high():
    """Tests solution function with a very high ratio, expecting a small side length."""
    # Test a ratio higher than the largest documented one (.5)
    # The loop condition is `primes / (2 * j - 1) >= ratio`. If ratio is high, the loop terminates quickly.
    # For j=3, primes=3. 3 / 5 = 0.6. If ratio=1.0, it should stop immediately.
    assert solution(1.0) == 3 # j starts at 3, loop condition 3/5 >= 1.0 is False. Returns j=3.

def test_solution_ratio_intermediate():
    """Tests solution function with an intermediate ratio."""
    # Test a ratio between .2 and .5
    # Since solution(.2) = 309, testing a value between .2 and .5 should yield a result between 309 and 11.
    # We test .3
    result = solution(.3)
    assert 11 < result < 309