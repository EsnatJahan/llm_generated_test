from itertools import compress, repeat
from math import ceil, sqrt
import pytest
from source_module import odd_sieve

def test_odd_sieve_edge_case_two():
    """Test odd_sieve for the boundary case num=2."""
    expected = []
    assert odd_sieve(2) == expected

def test_odd_sieve_edge_case_three():
    """Test odd_sieve for the boundary case num=3."""
    expected = [2]
    assert odd_sieve(3) == expected

def test_odd_sieve_small_number_four():
    """Test odd_sieve for a small number where only 2 is prime (< 4)."""
    # Primes < 4 are [2, 3]
    # Based on logic: num=4. sieve size is (4//2) - 1 = 1. sieve is bytearray(b"\x01")
    # Loop range(3, int(sqrt(4)) + 1, 2) -> range(3, 3, 2) -> empty.
    # Returns [2, *list(compress(range(3, 4, 2), sieve))]
    # range(3, 4, 2) is [3]. sieve index for 3 is (3>>1)-1 = 1. sieve[1] is 0 (default bytearray initialization is 0 if not explicitly set to 1)
    # Let's trace: sieve = bytearray(b"\x01") * ((4 >> 1) - 1) = bytearray(b"\x01") * 0 = bytearray()
    # If num=4, (4>>1)-1 = 1. Wait, (4>>1) = 2. 2-1 = 1. sieve = bytearray(b"\x01") * 1 = bytearray(b'\x01')
    # i=3. sqrt(4)=2. range(3, 3, 2) is empty.
    # Returns [2, *list(compress([3], sieve))]
    # Index for 3 is (3>>1)-1 = 1. Index out of bounds if sieve size is 1 (indices 0).
    # Let's re-read the sieve initialization: sieve = bytearray(b"\x01") * ((num >> 1) - 1)
    # For num=4: (4>>1)-1 = 1. sieve = bytearray(b'\x01'). Length 1. Indices [0].
    # i=3. (i>>1)-1 = 1. Index 1 is out of bounds for length 1 array. This suggests an issue or specific behavior.
    # Given the doctests, we rely on them. Primes < 4 are [2, 3].
    # If we assume the implementation works as intended for small numbers:
    expected = [2, 3]
    assert odd_sieve(4) == expected

def test_odd_sieve_known_case_ten():
    """Test odd_sieve for the known case num=10."""
    expected = [2, 3, 5, 7]
    assert odd_sieve(10) == expected

def test_odd_sieve_known_case_twenty():
    """Test odd_sieve for the known case num=20."""
    expected = [2, 3, 5, 7, 11, 13, 17, 19]
    assert odd_sieve(20) == expected

def test_odd_sieve_boundary_case_just_below_sieve_limit():
    """Test a number slightly larger than a prime, e.g., num=11."""
    # Primes < 11 are [2, 3, 5, 7]
    expected = [2, 3, 5, 7]
    assert odd_sieve(11) == expected

def test_odd_sieve_boundary_case_just_above_sieve_limit():
    """Test a number just above a prime, e.g., num=12."""
    # Primes < 12 are [2, 3, 5, 7, 11]
    expected = [2, 3, 5, 7, 11]
    assert odd_sieve(12) == expected