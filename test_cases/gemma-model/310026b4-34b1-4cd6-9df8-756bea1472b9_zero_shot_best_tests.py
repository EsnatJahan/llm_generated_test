from __future__ import annotations
import math
from itertools import permutations
import pytest
from source_module import is_prime, solution

def test_is_prime_edge_cases():
    """Tests is_prime function for boundary conditions 0, 1, 2, 3."""
    assert is_prime(0) is False
    assert is_prime(1) is False
    assert is_prime(2) is True
    assert is_prime(3) is True

def test_is_prime_small_non_primes():
    """Tests is_prime function for small composite numbers."""
    assert is_prime(4) is False  # Even
    assert is_prime(6) is False  # Even and divisible by 3
    assert is_prime(9) is False  # Divisible by 3
    assert is_prime(27) is False # Known non-prime
    assert is_prime(87) is False # Known non-prime

def test_is_prime_known_primes():
    """Tests is_prime function with known prime numbers."""
    assert is_prime(563) is True
    assert is_prime(2999) is True

def test_is_prime_known_non_prime():
    """Tests is_prime function with known non-prime numbers."""
    assert is_prime(67483) is False

def test_is_prime_large_prime():
    """Tests is_prime function with a larger prime number."""
    # 1000000007 is a prime number
    assert is_prime(1000000007) is True

def test_solution_n_equals_2():
    """Tests solution for n=2, expecting 0 based on doctest."""
    assert solution(2) == 0

def test_solution_n_equals_4():
    """Tests solution for n=4, expecting 4231 based on doctest."""
    assert solution(4) == 4231

def test_solution_n_equals_7():
    """Tests solution for n=7, expecting 7652413 based on doctest."""
    assert solution(7) == 7652413

def test_solution_n_equals_3():
    """Tests solution for n=3. Pandigital numbers are 123, 132, 213, 231, 312, 321."""
    # 123 (divisible by 3), 132 (even), 213 (divisible by 3), 231 (divisible by 3), 312 (even), 321 (divisible by 3)
    # All 3-digit pandigital numbers use digits 1, 2, 3. Sum of digits = 6. All are divisible by 3.
    # Therefore, no 3-digit pandigital prime exists.
    assert solution(3) == 0

def test_solution_n_equals_1():
    """Tests solution for n=1. Pandigital number is 1. 1 is not prime."""
    assert solution(1) == 0

def test_solution_n_equals_5():
    """Tests solution for n=5. Pandigital numbers use 1, 2, 3, 4, 5. Sum of digits = 15. All are divisible by 3."""
    # Since the sum of digits (1+2+3+4+5 = 15) is divisible by 3, all permutations are divisible by 3.
    assert solution(5) == 0