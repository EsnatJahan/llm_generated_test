from __future__ import annotations
import pytest
from source_module import prime_sieve
import math

def test_prime_sieve_standard_case_50():
    """Tests prime_sieve with a standard input of 50, checking against known result."""
    expected = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
    assert prime_sieve(50) == expected

def test_prime_sieve_smaller_case_25():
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

def test_prime_sieve_edge_case_input_1():
    """Tests prime_sieve with input 1, checking against known result (empty list)."""
    expected = []
    assert prime_sieve(1) == expected

def test_prime_sieve_edge_case_input_0():
    """Tests prime_sieve with input 0, expecting a ValueError due to input validation."""
    with pytest.raises(ValueError, match="Invalid input, please enter a positive integer."):
        prime_sieve(0)

def test_prime_sieve_negative_input():
    """Tests prime_sieve with a negative input, expecting a ValueError."""
    with pytest.raises(ValueError, match="Invalid input, please enter a positive integer."):
        prime_sieve(-5)