from __future__ import annotations
import pytest
from source_module import prime_sieve
import math

def test_prime_sieve_standard_case_50():
    """Tests prime_sieve with a standard input of 50, checking against known result."""
    expected = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
    assert prime_sieve(50) == expected

def test_prime_sieve_smaller_input_25():
    """Tests prime_sieve with input 25, checking against known result."""
    expected = [2, 3, 5, 7, 11, 13, 17, 19, 23]
    assert prime_sieve(25) == expected

def test_prime_sieve_small_input_10():
    """Tests prime_sieve with input 10, checking against known result."""
    expected = [2, 3, 5, 7]
    assert prime_sieve(10) == expected

def test_prime_sieve_input_9():
    """Tests prime_sieve with input 9, checking against known result."""
    expected = [2, 3, 5, 7]
    assert prime_sieve(9) == expected

def test_prime_sieve_input_2():
    """Tests prime_sieve with input 2, checking against known result."""
    expected = [2]
    assert prime_sieve(2) == expected

def test_prime_sieve_input_1():
    """Tests prime_sieve with input 1, checking against known result (edge case)."""
    expected = []
    assert prime_sieve(1) == expected

def test_prime_sieve_input_0_raises_value_error():
    """Tests that prime_sieve raises a ValueError for non-positive input 0."""
    with pytest.raises(ValueError) as excinfo:
        prime_sieve(0)
    assert "Invalid input, please enter a positive integer." in str(excinfo.value)

def test_prime_sieve_negative_input_raises_value_error():
    """Tests that prime_sieve raises a ValueError for negative input."""
    with pytest.raises(ValueError) as excinfo:
        prime_sieve(-5)
    assert "Invalid input, please enter a positive integer." in str(excinfo.value)

def test_prime_sieve_large_number():
    """Tests prime_sieve with a moderately larger number to ensure correctness."""
    # Primes up to 30: [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
    expected = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
    assert prime_sieve(30) == expected

def test_prime_sieve_number_just_above_square():
    """Tests a number slightly above a perfect square boundary (e.g., 26, sqrt(26) approx 5.1)."""
    # Primes up to 26: [2, 3, 5, 7, 11, 13, 17, 19, 23]
    expected = [2, 3, 5, 7, 11, 13, 17, 19, 23]
    assert prime_sieve(26) == expected

def test_prime_sieve_number_just_below_square():
    """Tests a number just below a perfect square boundary (e.g., 25, sqrt(25) = 5)."""
    # This is covered by test_prime_sieve_input_25, but testing 24 explicitly.
    # Primes up to 24: [2, 3, 5, 7, 11, 13, 17, 19, 23]
    expected = [2, 3, 5, 7, 11, 13, 17, 19, 23]