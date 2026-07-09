import pytest
from source_module import prime_sieve_eratosthenes

def test_prime_sieve_eratosthenes_case_10():
    """Test the function with input n=10, expecting [2, 3, 5, 7]."""
    expected = [2, 3, 5, 7]
    assert prime_sieve_eratosthenes(10) == expected

def test_prime_sieve_eratosthenes_case_20():
    """Test the function with input n=20, expecting [2, 3, 5, 7, 11, 13, 17, 19]."""
    expected = [2, 3, 5, 7, 11, 13, 17, 19]
    assert prime_sieve_eratosthenes(20) == expected

def test_prime_sieve_eratosthenes_edge_case_n_equals_2():
    """Test the function with a small prime input n=2, expecting [2]."""
    expected = [2]
    assert prime_sieve_eratosthenes(2) == expected

def test_prime_sieve_eratosthenes_edge_case_n_equals_1():
    """Test the function with n=1, expecting an empty list []."""
    expected = []
    assert prime_sieve_eratosthenes(1) == expected

def test_prime_sieve_eratosthenes_negative_input_raises_value_error():
    """Test that a negative input raises a ValueError."""
    with pytest.raises(ValueError) as excinfo:
        prime_sieve_eratosthenes(-1)
    assert "Input must be a positive integer" in str(excinfo.value)

def test_prime_sieve_eratosthenes_zero_input_raises_value_error():
    """Test that a zero input raises a ValueError."""
    with pytest.raises(ValueError) as excinfo:
        prime_sieve_eratosthenes(0)
    assert "Input must be a positive integer" in str(excinfo.value)

def test_prime_sieve_eratosthenes_large_prime_limit():
    """Test with a slightly larger number to ensure correctness (e.g., n=13)."""
    # Primes up to 13 are [2, 3, 5, 7, 11, 13]
    expected = [2, 3, 5, 7, 11, 13]
    assert prime_sieve_eratosthenes(13) == expected

def test_prime_sieve_eratosthenes_boundary_case_just_below_square():
    """Test a number just below a perfect square boundary (e.g., n=8)."""
    # Primes up to 8 are [2, 3, 5, 7]
    expected = [2, 3, 5, 7]
    assert prime_sieve_eratosthenes(8) == expected

def test_prime_sieve_eratosthenes_boundary_case_just_above_square():
    """Test a number just above a perfect square boundary (e.g., n=9)."""
    # Primes up to 9 are [2, 3, 5, 7]
    expected = [2, 3, 5, 7]
    assert prime_sieve_eratosthenes(9) == expected