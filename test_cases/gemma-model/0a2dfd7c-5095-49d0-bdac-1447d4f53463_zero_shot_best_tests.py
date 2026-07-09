from itertools import takewhile
import math
from collections.abc import Iterator
import pytest
from source_module import is_prime, prime_generator, solution

def test_is_prime_small_primes():
    """Tests is_prime for small prime numbers."""
    assert is_prime(2) is True
    assert is_prime(3) is True
    assert is_prime(5) is True
    assert is_prime(7) is True

def test_is_prime_small_non_primes():
    """Tests is_prime for small non-prime numbers."""
    assert is_prime(4) is False  # Even number
    assert is_prime(6) is False  # Even number and multiple of 3
    assert is_prime(9) is False  # Multiple of 3
    assert is_prime(1) is False
    assert is_prime(0) is False
    assert is_prime(-5) is False # Negative number

def test_is_prime_larger_primes():
    """Tests is_prime for larger prime numbers."""
    assert is_prime(2999) is True
    assert is_prime(101) is True
    assert is_prime(997) is True

def test_is_prime_larger_non_primes():
    """Tests is_prime for larger composite numbers."""
    assert is_prime(25) is False
    assert is_prime(100) is False
    assert is_prime(999) is False

def test_prime_generator_first_primes():
    """Tests that prime_generator yields the first few primes correctly."""
    gen = prime_generator()
    assert next(gen) == 2
    assert next(gen) == 3
    assert next(gen) == 5
    assert next(gen) == 7
    assert next(gen) == 11

def test_prime_generator_sequence_integrity():
    """Tests that prime_generator produces the correct sequence of primes."""
    primes = list(prime_generator())
    # Check the first few elements against known primes
    assert primes[0] == 2
    assert primes[1] == 3
    assert primes[2] == 5
    assert primes[3] == 7
    assert primes[4] == 11
    assert primes[5] == 13

def test_solution_known_values():
    """Tests solution function against known correct values from doctests."""
    assert solution(1000) == 76127
    assert solution(5000) == 1548136
    assert solution(10000) == 5736396
    assert solution(7) == 10

def test_solution_edge_case_small_n():
    """Tests solution for a very small boundary n (n=2)."""
    # Primes below 2: None. Sum should be 0.
    assert solution(2) == 0

def test_solution_edge_case_n_just_above_prime():
    """Tests solution where n is just above a prime."""
    # Primes below 11: 2 + 3 + 5 + 7 = 17
    assert solution(11) == 17

def test_solution_edge_case_n_equals_prime():
    """Tests solution where n equals a prime number."""
    # Primes below 7: 2 + 3 + 5 = 10
    assert solution(7) == 10

def test_solution_large_n_boundary():
    """Tests solution with a large boundary n, ensuring correct summation."""
    # Test a value between known points, e.g., n=30
    # Primes below 30: 2, 3, 5, 7, 11, 13, 17, 19, 23, 29
    # Sum = 129
    assert solution(30) == 129

# --- New tests from Iteration 2 ---
from itertools import takewhile
import math
from collections.abc import Iterator
import pytest
from unittest.mock import patch
from source_module import is_prime, prime_generator, solution

def test_is_prime_boundary_cases():
    # FIX: Test the boundary conditions explicitly mentioned in the docstring (0, 1, 2, 3)
    assert is_prime(0) is False
    assert is_prime(1) is False
    assert is_prime(2) is True
    assert is_prime(3) is True
    assert is_prime(4) is False  # Even number
    assert is_prime(9) is False  # Multiple of 3

def test_is_prime_small_primes():
    # FIX: Ensure small primes are correctly identified.
    assert is_prime(5) is True
    assert is_prime(7) is True
    assert is_prime(11) is True

def test_is_prime_small_non_primes():
    # FIX: Ensure small composite numbers are correctly identified.
    assert is_prime(4) is False
    assert is_prime(6) is False
    assert is_prime(8) is False
    assert is_prime(9) is False
    assert is_prime(15) is False

def test_is_prime_large_prime():
    # FIX: Test a larger known prime number to ensure the loop logic works correctly.
    assert is_prime(2999) is True

def test_is_prime_large_composite():
    # FIX: Test a larger composite number to ensure the loop logic correctly finds factors.
    assert is_prime(2998) is False # Even
    assert is_prime(3000) is False # Multiple of 2, 3, 5

def test_prime_generator_starts_correctly():
    # FIX: Verify that the generator starts yielding from the first prime, 2.
    gen = prime_generator()
    assert next(gen) == 2
    assert next(gen) == 3
    assert next(gen) == 5

def test_prime_generator_sequence_integrity():
    # FIX: Test a small sequence to ensure the generator produces primes in order.
    gen = prime_generator()
    expected_primes = [2, 3, 5, 7, 11, 13]
    actual_primes = [next(gen) for _ in range(len(expected_primes))]
    assert actual_primes == expected_primes

@patch('source_module.prime_generator')
def test_solution_small_n_exact_match(mock_prime_generator):
    # FIX: Test solution(7) explicitly using mocking to ensure the sum logic is correct based on doctest.
    # The doctest expects solution(7) == 10 (2 + 3 + 5).
    mock_gen = patch('source_module.prime_generator', return_value=iter([2, 3, 5, 7, 11, 13, 17]))
    mock_prime_generator.return_value = mock_gen
    
    # Since solution uses takewhile, we need to ensure the generator yields up to n (exclusive).
    # For n=7, it should sum primes < 7, which are 2, 3, 5. Sum = 10.
    assert solution(7) == 10