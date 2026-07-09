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

def test_prime_check_small_composite():
    """Test prime_check for a small composite number (e.g., 4)."""
    assert prime_check(4) is False

def test_prime_check_small_prime():
    """Test prime_check for a small prime number (e.g., 7)."""
    assert prime_check(7) is True

def test_prime_check_small_composite_divisible_by_2():
    """Test prime_check for an even number greater than 2 (e.g., 10)."""
    assert prime_check(10) is False

def test_prime_check_small_composite_divisible_by_3():
    """Test prime_check for a composite number divisible by 3 (e.g., 9)."""
    assert prime_check(9) is False

def test_prime_check_composite_divisible_by_5():
    """Test prime_check for a composite number divisible by 5 (e.g., 25)."""
    assert prime_check(25) is False

def test_prime_check_larger_prime():
    """Test prime_check for a moderately large prime number (e.g., 13)."""
    assert prime_check(13) is True

def test_prime_check_larger_composite():
    """Test prime_check for a moderately large composite number (e.g., 21)."""
    assert prime_check(21) is False

def test_prime_check_larger_composite_with_step_6():
    """Test prime_check for a composite number that requires the j+=6 optimization (e.g., 49)."""
    # 49 = 7*7. Should be caught by j=5, j+2=7.
    assert prime_check(49) is False

def test_prime_check_larger_prime_near_boundary():
    """Test prime_check for a larger prime number (e.g., 97)."""
    assert prime_check(97) is True

def test_prime_check_larger_composite_near_boundary():
    """Test prime_check for a larger composite number (e.g., 91 = 7*13)."""
    assert prime_check(91) is False