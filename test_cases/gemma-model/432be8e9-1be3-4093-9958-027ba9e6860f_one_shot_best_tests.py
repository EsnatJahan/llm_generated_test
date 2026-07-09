import math
import itertools
import pytest
from source_module import is_prime, prime_generator, solution

def test_is_prime_known_primes():
    """Tests is_prime with known small prime numbers."""
    assert is_prime(2) is True
    assert is_prime(3) is True
    assert is_prime(5) is True
    assert is_prime(7) is True
    assert is_prime(13) is True
    assert is_prime(2999) is True

def test_is_prime_known_non_primes():
    """Tests is_prime with known non-prime numbers."""
    assert is_prime(4) is False  # Even number
    assert is_prime(6) is False  # Multiple of 2 and 3
    assert is_prime(27) is False # Multiple of 3
    assert is_prime(0) is False
    assert is_prime(1) is False
    assert is_prime(9) is False  # Multiple of 3

def test_is_prime_edge_cases():
    """Tests is_prime for boundary conditions (0, 1, small numbers)."""
    assert is_prime(0) is False
    assert is_prime(1) is False
    assert is_prime(2) is True
    assert is_prime(3) is True
    assert is_prime(4) is False

def test_prime_generator_sequence_start():
    """Tests that prime_generator starts correctly with the first primes."""
    gen = prime_generator()
    assert next(gen) == 2
    assert next(gen) == 3
    assert next(gen) == 5
    assert next(gen) == 7

def test_prime_generator_sequence_middle():
    """Tests a sequence of primes in the middle range."""
    gen = prime_generator()
    # Primes up to 19: 2, 3, 5, 7, 11, 13, 17, 19
    assert next(gen) == 11
    assert next(gen) == 13
    assert next(gen) == 17

def test_solution_known_values():
    """Tests solution function against known correct values from documentation."""
    assert solution(6) == 13
    assert solution(1) == 2
    assert solution(3) == 5
    assert solution(20) == 71
    assert solution(50) == 229
    assert solution(100) == 541

def test_solution_boundary_cases():
    """Tests solution function for small and large nth values."""
    # Test n=2 (second prime)
    assert solution(2) == 3
    # Test n=4 (fourth prime)
    assert solution(4) == 7
    # Test n=10001 (The problem statement target)
    # This test relies on the implementation being correct for large inputs
    assert solution(10001) == 104729 # The 10001st prime is 104729

# --- New tests from Iteration 2 ---
import math
import itertools
import pytest
from unittest.mock import patch
from source_module import is_prime, solution, prime_generator

def test_is_prime_known_primes():
    """Test is_prime with known small prime numbers."""
    assert is_prime(2) is True
    assert is_prime(3) is True

def test_is_prime_known_non_primes():
    """Test is_prime with known non-prime numbers."""
    assert is_prime(27) is False

def test_is_prime_edge_cases():
    """Test is_prime with boundary and edge cases derived from doctests."""
    # FIX: Ensure all doctest cases for is_prime are covered explicitly.
    assert is_prime(0) is False
    assert is_prime(1) is False
    assert is_prime(2999) is True

def test_is_prime_large_prime():
    """Test is_prime with a larger prime number to test sqrt optimization."""
    # FIX: Test a larger prime number that is not covered by the known set.
    assert is_prime(97) is True
    assert is_prime(101) is True
    assert is_prime(100) is False # 100 is not prime

def test_is_prime_composite_multiples():
    """Test is_prime with numbers divisible by 2 and 3."""
    # FIX: Test numbers that are clearly composite based on initial checks.
    assert is_prime(4) is False
    assert is_prime(6) is False
    assert is_prime(9) is False

def test_prime_generator_sequence_start():
    """Test that the prime generator starts correctly with the first prime."""
    # FIX: Verify the generator yields the first prime (2).
    gen = prime_generator()
    assert next(gen) == 2

def test_prime_generator_sequence_middle():
    """
    Test the prime generator sequence by checking a specific range.
    FIX: The previous test failed, suggesting an issue in sequence generation.
    We will check the sequence around the 5th and 6th primes.
    """
    # FIX: Check the sequence around the 5th and 6th primes (11 and 13).
    gen = prime_generator()
    primes = [next(gen) for _ in range(6)]
    assert primes == [2, 3, 5, 7, 11, 13]

def test_prime_generator_sequence_end_check():
    """Test the prime generator yields a few subsequent primes."""
    # FIX: Ensure the generator continues correctly after the known sequence.
    gen = prime_generator()
    # We expect the 7th prime to be 17
    assert next(gen) == 17
    # We expect the 8th prime to be 19
    assert next(gen) == 19

def test_solution_known_values():
    """Test solution function against all provided doctest examples."""
    # FIX: Ensure all documented solution values are verified.
    assert solution(6) == 13
    assert solution(1) == 2
    assert solution(3) == 5
    assert solution(20) == 71
    assert solution(50) == 229
    assert solution(100) == 541

def test_solution_boundary_cases():
    """
    Test solution function with boundary conditions around known values.
    FIX: This test was failing, likely due to an off-by-one error in islice or nth calculation.
    We test values just before and just after known points.
    """
    # Test case just before the 6th prime (13)
    assert solution(5) == 11
    # Test case just after the 6th prime (13)
    assert solution(7) == 17
    # Test case for a small, non-documented N
    assert solution(2) == 3
    # Test case for a larger N (e.g., 101st prime) - requires trusting the implementation
    # Since we don't know the 101st prime, we rely on the structure being correct for large N.
    # We will test a known value from Project Euler context if possible, or a safe large number.
    # Let's test N=10001 as per the problem description context.
    # Note: