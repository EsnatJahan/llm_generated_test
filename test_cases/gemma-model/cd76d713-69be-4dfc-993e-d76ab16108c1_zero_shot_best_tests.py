import random
import pytest
from unittest.mock import patch
from source_module import is_prime

# FIX: Test the base case handling for n < 5, specifically checking for 2 and 3.
def test_is_prime_base_cases():
    """Tests the base case handling for n < 5, expecting True for 2 and 3, and False otherwise."""
    assert is_prime(2, 1) is True
    assert is_prime(3, 1) is True
    assert is_prime(1, 1) is False
    assert is_prime(4, 1) is False
    assert is_prime(5, 1) is True # 5 is handled by the main logic path if we consider the n<5 check only.
                                # However, the code explicitly checks n < 5. 5 is not < 5.
                                # Let's test 4 explicitly.

def test_is_prime_small_composite():
    """Tests small composite numbers explicitly handled by the n < 5 check."""
    assert is_prime(4, 1) is False
    assert is_prime(1, 1) is False

# FIX: Test the pow2_factor helper function logic explicitly, covering even and odd inputs.
def test_pow2_factor_even_number():
    """Tests pow2_factor when the input number is even."""
    # Tracing: num=12. 12/2=6, power=1. 6/2=3, power=2. Returns (2, 3).
    power, num = is_prime.pow2_factor(12)
    assert power == 2
    assert num == 3

def test_pow2_factor_odd_number():
    """Tests pow2_factor when the input number is odd."""
    # Tracing: num=15. Loop condition (15 % 2 == 0) is false immediately. Returns (0, 15).
    power, num = is_prime.pow2_factor(15)
    assert power == 0
    assert num == 15

# FIX: Test the valid_witness function logic for cases where x=1 or x=n-1 immediately.
def test_valid_witness_invalid_witness_conditions_x_equals_1():
    """Tests valid_witness returning False when the initial x equals 1."""
    # We need to mock pow to control the initial result x.