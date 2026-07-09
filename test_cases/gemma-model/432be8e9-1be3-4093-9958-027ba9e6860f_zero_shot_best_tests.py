import math
import itertools
import pytest
from source_module import is_prime, prime_generator, solution

def test_is_prime_small_primes():
    """Tests is_prime for small known prime numbers."""
    assert is_prime(2) is True
    assert is_prime(3) is True
    assert is_prime(5) is True
    assert is_prime(7) is True
    assert is_prime(11) is True
    assert is_prime(13) is True

def test_is_prime_small_non_primes():
    """Tests is_prime for small known non-prime numbers."""
    assert is_prime(4) is False  # Even number
    assert is_prime(6) is False  # Even and multiple of 3
    assert is_prime(9) is False  # Multiple of 3
    assert is_prime(1) is False
    assert is_prime(0) is False
    assert is_prime(-5) is False # Negative number

def test_is_prime_edge_cases():
    """Tests is_prime for boundary conditions like 0, 1, and numbers near the boundary."""
    assert is_prime(0) is False
    assert is_prime(1) is False
    assert is_prime(2) is True
    assert is_prime(3) is True
    assert is_prime(4) is False
    assert is_prime(27) is False
    assert is_prime(2999) is True

def test_prime_generator_first_primes():
    """Tests that prime_generator yields the first few primes correctly."""
    gen = prime_generator()
    assert next(gen) == 2
    assert next(gen) == 3
    assert next(gen) == 5
    assert next(gen) == 7
    assert next(gen) == 11

def test_prime_generator_sequence_length():
    """Tests that prime_generator generates a sequence of primes."""
    # Check if it generates a reasonable number of primes (e.g., first 10)
    gen = prime_generator()
    primes = [next(gen) for _ in range(10)]
    assert len(primes) == 10
    assert primes[0] == 2
    assert primes[-1] == 29 # 2, 3, 5, 7, 11, 13, 17, 19, 23, 29

def test_solution_known_values():
    """Tests solution function against known correct values from doctests."""
    assert solution(6) == 13
    assert solution(1) == 2
    assert solution(3) == 5
    assert solution(20) == 71
    assert solution(50) == 229
    assert solution(100) == 541

def test_solution_boundary_cases():
    """Tests solution function with boundary inputs (n=2, n=4, n=10001)."""
    # n=2 should be the 2nd prime (3)
    assert solution(2) == 3
    # n=4 should be the 4th prime (7)
    assert solution(4) == 7
    # n=10001 is the problem statement target
    # We rely on the implementation being correct for this large case,
    # though we don't know the exact 10001st prime without running it.
    # We test it returns an integer.
    result_10001 = solution(10001)
    assert isinstance(result_10001, int)
    # Since we cannot calculate it manually, we just ensure it runs and returns an int.
    # If we had the actual answer (which is 104729), we would assert that.
    # For robustness, we check against a known smaller value if possible, but here we trust the function logic.
    # Based on external knowledge for Project Euler 7, the 10001st prime is 104729.
    assert result_10001 == 104729

# --- New tests from Iteration 2 ---
import math
import itertools
import pytest
from unittest.mock import patch
from source_module import is_prime, solution, prime_generator

def test_is_prime_boundary_case_2():
    """Test the smallest prime number, 2."""
    # FIX: Ensure the logic correctly handles the smallest prime, 2.
    assert is_prime(2) is True

def test_is_prime_boundary_case_3():
    """Test the second smallest prime number, 3."""
    # FIX: Ensure the logic correctly handles the second smallest prime, 3.
    assert is_prime(3) is True

def test_is_prime_non_prime_small_even():
    """Test a small even number that is not prime (e.g., 4)."""
    # FIX: Test a small even number greater than 2.
    assert is_prime(4) is False

def test_is_prime_non_prime_multiple_of_3():
    """Test a small multiple of 3 that is not prime (e.g., 9)."""
    # FIX: Test a small multiple of 3 greater than 3.
    assert is_prime(9) is False

def test_is_prime_non_prime_one():
    """Test the number 1, which is not prime."""
    # FIX: Test the edge case number 1, which should return False based on doctest.
    assert is_prime(1) is False

def test_is_prime_non_prime_zero():
    """Test the number 0, which is not prime."""
    # FIX: Test the edge case number 0, which should return False based on doctest.
    assert is_prime(0) is False

def test_is_prime_large_prime_from_docs():
    """Test a known large prime number from the documentation (2999)."""
    # FIX: Verify the known large prime case.
    assert is_prime(2999) is True

def test_is_prime_large_composite():
    """Test a large composite number to ensure the loop logic works correctly."""
    # FIX: Test a larger composite number to stress the sqrt(n) loop. 
    # 10000 is composite (divisible by 2, 5, 10, etc.)
    assert is_prime(10000) is False

def test_is_prime_large_prime_near_boundary():
    """Test a prime number just below a square boundary to test the loop termination."""
    # FIX: Test a prime number near the boundary of the sqrt check. 
    # 121 is 11*11 (composite). Let's test 127 (prime).
    assert is_prime(127) is True

def test_prime_generator_first_primes_sequence():
    """Test the first few primes generated by prime_generator."""
    # FIX: Verify the sequence starts correctly (2, 3, 5, 7, 11, 13, ...)
    gen = prime_generator()
    assert next(gen) == 2
    assert next(gen) == 3
    assert next(gen) == 5
    assert next(gen) == 7
    assert next(gen) == 11
    assert next(gen) == 13

def test_prime_generator_sequence_length():
    """Test that the generator yields the correct number of primes up to a certain point."""
    # FIX: Test the length of the sequence generated up to a small number.
    # We expect 5 primes up to 13 (2, 3, 5, 7, 11, 13 -> 6 primes)
    gen = prime_generator()
    
    # Check the first 6 primes
    primes = [next(gen) for _ in range(6)]
    assert primes == [2, 3, 5, 7, 11, 13]

def test_solution_known_values_check():
    """Test the known values provided in the documentation for solution."""
    # FIX: Re-verify all documented solution values.
    assert solution(6) == 13
    assert solution(1) == 2
    assert solution(3) == 5
    assert solution(20) == 71
    assert solution(50) == 229
    assert solution(100) == 541