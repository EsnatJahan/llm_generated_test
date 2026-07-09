from itertools import compress, repeat
from math import ceil, sqrt
import pytest
from source_module import odd_sieve

def test_odd_sieve_edge_case_two():
    """Tests the edge case where num is 2, expecting an empty list."""
    assert odd_sieve(2) == []

def test_odd_sieve_edge_case_three():
    """Tests the edge case where num is 3, expecting [2]."""
    assert odd_sieve(3) == [2]

def test_odd_sieve_small_limit_ten():
    """Tests the case for num=10, expecting [2, 3, 5, 7]."""
    assert odd_sieve(10) == [2, 3, 5, 7]

def test_odd_sieve_larger_limit_twenty():
    """Tests the case for num=20, expecting [2, 3, 5, 7, 11, 13, 17, 19]."""
    expected = [2, 3, 5, 7, 11, 13, 17, 19]
    assert odd_sieve(20) == expected

def test_odd_sieve_boundary_case_just_above_limit():
    """Tests a boundary case slightly above a known result, e.g., num=11."""
    # Primes < 11 are [2, 3, 5, 7]
    assert odd_sieve(11) == [2, 3, 5, 7]

def test_odd_sieve_larger_limit_thirty():
    """Tests a larger input to ensure the sieve works correctly for a larger range."""
    # Primes < 30 are [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
    expected = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
    assert odd_sieve(30) == expected

def test_odd_sieve_large_limit_fifty():
    """Tests a moderately larger input to check general functionality."""
    # Primes < 50: [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
    expected = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
    assert odd_sieve(50) == expected