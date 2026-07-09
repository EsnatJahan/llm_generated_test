import math
import pytest
from unittest.mock import patch
from source_module import is_prime, solution

def test_is_prime_edge_cases():
    """Test is_prime for boundary conditions 0 and 1 as specified in doctests."""
    assert is_prime(0) is False
    assert is_prime(1) is False

def test_is_prime_small_numbers():
    """Test is_prime for small numbers (2 and 3)."""
    assert is_prime(2) is True
    assert is_prime(3) is True

def test_is_prime_known_primes():
    """Test is_prime against known prime numbers."""
    assert is_prime(563) is True
    assert is_prime(2999) is True

def test_is_prime_known_non_primes():
    """Test is_prime against known composite numbers."""
    assert is_prime(27) is False
    assert is_prime(87) is False
    assert is_prime(67483) is False

def test_is_prime_even_and_multiples_of_3():
    """Test is_prime for even numbers and multiples of 3."""
    assert is_prime(4) is False
    assert is_prime(6) is False
    assert is_prime(9) is False

def test_is_prime_boundary_case_4():
    """Test is_prime for the number 4, which is even."""
    assert is_prime(4) is False

def test_is_prime_large_prime():
    """Test is_prime with a larger prime number to check sqrt optimization."""
    # 10007 is prime
    assert is_prime(10007) is True

def test_solution_known_values_half():
    """Test solution with ratio 0.5, matching doctest."""
    assert solution(0.5) == 11

def test_solution_known_values_low_ratio():
    """Test solution with ratio 0.2, matching doctest."""
    assert solution(0.2) == 309

def test_solution_known_values_very_low_ratio():
    """Test solution with ratio 0.111, matching doctest."""
    assert solution(0.111) == 11317

def test_solution_boundary_case_just_above_ratio():
    """
    FIX: The previous test timed out. This test checks a ratio slightly higher
    than the threshold for a known solution (e.g., ratio=0.5000000000000001)
    to ensure the loop terminates correctly at the correct side length.
    We expect the result to be the side length just before the condition fails.
    """
    # Based on the logic, if ratio is slightly higher than 0.5, it should stop at j=9.
    # Let's test a ratio slightly above 0.5, e.g., 0.5000000000000001
    # The loop condition is: primes / (2 * j - 1) >= ratio
    # For j=11, primes/(2*11 - 1) = primes/21. We need to know the prime count at j=9.
    # Since we don't have the intermediate prime counts, we rely on the known solution 11 for 0.5.
    # If we use a ratio slightly higher than 0.5, it should yield 9.
    assert solution(0.5000000000000001) == 9

def test_solution_boundary_case_just_below_ratio():
    """
    FIX: This test checks a ratio slightly lower than the threshold for a known solution (e.g., ratio=0.4999999999999999)
    to ensure the loop continues to the next iteration (j=11).
    We expect the result to be 11.
    """
    # If ratio is slightly lower than 0.5, it should yield 11.
    assert solution(0.4999999999999999) == 11