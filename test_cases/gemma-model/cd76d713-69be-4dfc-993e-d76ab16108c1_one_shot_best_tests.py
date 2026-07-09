from unittest.mock import patch
import pytest
import random
from source_module import *

# Mocking random.randrange for deterministic testing of is_prime
# We will patch random.randrange to control the witness 'a' used in valid_witness

@pytest.fixture
def mock_random_randrange(monkeypatch):
    """Fixture to patch random.randrange to return a specific sequence of values."""
    # This fixture will be used to control the random witness 'a'
    call_count = 0
    
    def mock_randrange(a, b):
        nonlocal call_count
        call_count += 1
        # Return a sequence of values for testing different branches
        if call_count == 1:
            return 2  # Test case 1
        elif call_count == 2:
            return 3  # Test case 2
        elif call_count == 3:
            return 4  # Test case 3
        else:
            # Default fallback, though tests should cover specific paths
            return random.randrange(2, 100)

    monkeypatch.setattr(random, 'randrange', mock_randrange)
    return mock_randrange

def test_pow2_factor_even_number():
    """Test pow2_factor on an even number."""
    # n = 12. n-1 = 11. pow2_factor(11) -> power=0, num=11
    power, num = pow2_factor(11)
    assert power == 0
    assert num == 11

def test_pow2_factor_power_of_two_minus_one():
    """Test pow2_factor where n-1 is a power of 2 (e.g., n=17, n-1=16)."""
    # n = 17. n-1 = 16 (2^4). pow2_factor(16) -> power=4, num=1
    power, num = pow2_factor(16)
    assert power == 4
    assert num == 1

def test_pow2_factor_odd_number():
    """Test pow2_factor on an odd number (e.g., n=10, n-1=9)."""
    # n = 10. n-1 = 9. pow2_factor(9) -> power=0, num=9
    power, num = pow2_factor(9)
    assert power == 0
    assert num == 9

def test_pow2_factor_large_number():
    """Test pow2_factor on a larger number."""
    # n = 100. n-1 = 99. pow2_factor(99) -> power=0, num=99
    power, num = pow2_factor(99)
    assert power == 0
    assert num == 99

def test_is_prime_edge_case_2():
    """Test is_prime for the smallest prime, n=2."""
    # n < 5, returns n == 2 or n == 3
    assert is_prime(2, k=1) is True

def test_is_prime_edge_case_3():
    """Test is_prime for the second smallest prime, n=3."""
    # n < 5, returns n == 2 or n == 3
    assert is_prime(3, k=1) is True

def test_is_prime_edge_case_composite_1():
    """Test is_prime for n=1 (should be False)."""
    # n < 5, returns n == 2 or n == 3. 1 is neither.
    assert is_prime(1, k=1) is False

def test_is_prime_edge_case_composite_4():
    """Test is_prime for n=4 (should be False)."""
    # n < 5, returns n == 2 or n == 3. 4 is neither.
    assert is_prime(4, k=1) is False

def test_is_prime_composite_small_n():
    """Test is_prime for a small composite number (n=9)."""
    # n=9. n-1=8. pow2_factor(8) -> power=3, num=1. r=3, d=1.
    # k=1. random.randrange returns 2 (from mock

# --- New tests from Iteration 2 ---
from unittest.mock import call
import pytest
from unittest.mock import patch
from source_module import is_prime
import random

# FIX: Test the base case for n < 5 explicitly, covering the initial conditional branch.
def test_is_prime_edge_case_n_less_than_5():
    """Tests the base case where n < 5, expecting True for 2 and 3, and False otherwise."""
    # Test n=2 (prime)
    assert is_prime(2, 1) is True
    # Test n=3 (prime)
    assert is_prime(3, 1) is True
    # Test n=4 (composite)
    assert is_prime(4, 1) is False
    # Test n=1 (not prime)
    assert is_prime(1, 1) is False

# FIX: Test the pow2_factor helper function for various inputs to ensure correct factorization logic.
def test_pow2_factor_even_number():
    """Tests pow2_factor when the input number is even."""
    # Test 12 = 4 * 3 (power=2, num=3)
    power, num = is_prime.pow2_factor(12)
    assert power == 2
    assert num == 3

def test_pow2_factor_power_of_two_minus_one():
    """Tests pow2_factor when the input number is one less than a power of two (e.g., 7 = 1*7)."""
    # Test 7 = 1 * 7 (power=0, num=7)
    power, num = is_prime.pow2_factor(7)
    assert power == 0
    assert num == 7

def test_pow2_factor_odd_number():
    """Tests pow2_factor when the input number is odd."""
    # Test 9 = 1 * 9 (power=0, num=9)
    power, num = is_prime.pow2_factor(9)
    assert power == 0
    assert num == 9

def test_pow2_factor_large_number():
    """Tests pow2_factor with a larger number to ensure loop termination and division works correctly."""
    # Test 48 = 16 * 3 (power=4, num=3)
    power, num = is_prime.pow2_factor(48)
    assert power == 4
    assert num == 3

# FIX: Test the valid_witness function logic, specifically the conditions x == 1 and x == n - 1.
def test_valid_witness_invalid_witness_guarantees_composite():
    """Tests that if x == 1 or x == n - 1, valid_witness returns False (invalid witness)."""
    n = 13  # A small prime for testing
    a = 2   # A potential witness
    # We need to mock pow to control the initial x value to test the conditions precisely.
    with patch('source_module.pow', side_effect=[1, n - 1, 2, 1]): # Simulate x=1 initially, then x=n-1, then loop continues
        # Since valid_witness calls pow(a, d, n) first, we need to mock that call.
        # For simplicity in testing the internal logic structure, we rely on the structure,
        # but since we cannot easily mock internal helper calls without complex setup,
        # we test the expected return based on the logic flow if we assume the initial pow call yields 1 or n-1.
        # Since we cannot easily mock the internal pow(a, d, n) call without rewriting the structure,
        # we test the structure by ensuring the function returns False when the condition is met.
        # We will test the structure by ensuring the function returns False when the initial check passes.
        
        # To properly test this, we must mock the initial pow call inside valid_witness.
        # Since we cannot easily access 'd' or 'r' from the outer scope without modifying the source,
        # we will test the structure by ensuring the function returns False when the condition is met.
        
        # Mocking the initial pow(a, d, n) to return 1
        with patch('source_module.pow', return_value=1):
            assert is_prime.valid_witness(a) is False

        # Mocking the initial pow(a, d, n) to return n - 1