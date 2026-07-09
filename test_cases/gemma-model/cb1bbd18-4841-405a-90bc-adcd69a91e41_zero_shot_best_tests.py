import pytest
from source_module import prime_check

def test_prime_check_edge_case_one():
    """Test prime_check for n=1, which should return False."""
    assert prime_check(1) is False

def test_prime_check_edge_case_zero():
    """Test prime_check for n=0, which should return False."""
    assert prime_check(0) is False

def test_prime_check_edge_case_negative():
    """Test prime_check for negative numbers, which should return False."""
    assert prime_check(-5) is False

def test_prime_check_smallest_primes():
    """Test prime_check for the smallest prime numbers (2 and 3)."""
    assert prime_check(2) is True
    assert prime_check(3) is True

def test_prime_check_small_composite_numbers():
    """Test prime_check for small composite numbers (e.g., 4, 6, 9)."""
    assert prime_check(4) is False
    assert prime_check(6) is False
    assert prime_check(9) is False

def test_prime_check_small_primes():
    """Test prime_check for small prime numbers (e.g., 5, 7, 11)."""
    assert prime_check(5) is True
    assert prime_check(7) is True
    assert prime_check(11) is True

def test_prime_check_larger_prime():
    """Test prime_check for a moderately sized prime number (e.g., 13)."""
    assert prime_check(13) is True

def test_prime_check_larger_composite():
    """Test prime_check for a moderately sized composite number (e.g., 25)."""
    assert prime_check(25) is False

def test_prime_check_larger_composite_divisible_by_three():
    """Test prime_check for a composite number divisible by 3 (e.g., 21)."""
    assert prime_check(21) is False

def test_prime_check_larger_prime_near_boundary():
    """Test prime_check for a larger prime number (e.g., 97)."""
    assert prime_check(97) is True

def test_prime_check_larger_composite_near_boundary():
    """Test prime_check for a larger composite number (e.g., 91 = 7*13)."""
    assert prime_check(91) is False

def test_prime_check_larger_prime_boundary():
    """Test prime_check for a larger prime number (e.g., 101)."""
    assert prime_check(101) is True