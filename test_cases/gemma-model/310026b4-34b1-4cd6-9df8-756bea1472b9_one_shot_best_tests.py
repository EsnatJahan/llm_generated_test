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

def test_is_prime_small_composites():
    """Tests is_prime function for small composite numbers."""
    assert is_prime(4) is False
    assert is_prime(6) is False
    assert is_prime(9) is False
    assert is_prime(27) is False

def test_is_prime_known_primes():
    """Tests is_prime function with known prime numbers."""
    assert is_prime(563) is True
    assert is_prime(2999) is True

def test_is_prime_known_non_primes():
    """Tests is_prime function with known non-prime numbers."""
    assert is_prime(87) is False
    assert is_prime(67483) is False

def test_is_prime_even_and_multiples_of_three():
    """Tests is_prime function for even numbers and multiples of 3."""
    assert is_prime(8) is False
    assert is_prime(15) is False
    assert is_prime(30) is False

def test_is_prime_larger_prime():
    """Tests is_prime function with a larger prime number."""
    # 997 is prime
    assert is_prime(997) is True

def test_solution_n_equals_2():
    """Tests solution function for n=2, expecting 0 based on doctest."""
    assert solution(2) == 0

def test_solution_n_equals_4():
    """Tests solution function for n=4, expecting 4231 based on doctest."""
    assert solution(4) == 4231

def test_solution_n_equals_7():
    """Tests solution function for n=7, expecting 7652413 based on doctest."""
    assert solution(7) == 7652413

def test_solution_n_equals_3():
    """Tests solution function for n=3. Pandigital numbers use digits 1, 2, 3."""
    # Permutations of "123": 123 (divisible by 3), 132 (even), 213 (divisible by 3), 231 (divisible by 3), 312 (even), 321 (divisible by 3)
    # Since all 3-digit pandigitals (1-3) are divisible by 3 (sum of digits = 6), the result should be 0.
    assert solution(3) == 0

def test_solution_n_equals_1():
    """Tests solution function for n=1. Pandigital number is '1'. 1 is not prime."""
    # Pandigital string is "1". Permutations: [1]. is_prime(1) is False. Result should be 0.
    assert solution(1) == 0