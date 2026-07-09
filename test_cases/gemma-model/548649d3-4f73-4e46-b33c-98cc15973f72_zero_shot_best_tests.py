from __future__ import annotations
import pytest
from source_module import *
from math import gcd

def test_pollard_rho_input_less_than_two():
    """Test that pollard_rho raises ValueError for input num < 2."""
    with pytest.raises(ValueError, match="The input value cannot be less than 2"):
        pollard_rho(1)
    with pytest.raises(ValueError, match="The input value cannot be less than 2"):
        pollard_rho(0)
    with pytest.raises(ValueError, match="The input value cannot be less than 2"):
        pollard_rho(-5)

def test_pollard_rho_even_number():
    """Test that pollard_rho correctly returns 2 for even numbers > 2."""
    # Based on the code logic: if num > 2 and num % 2 == 0: return 2
    assert pollard_rho(100) == 2
    assert pollard_rho(10) == 2

def test_pollard_rho_known_large_prime_factor():
    """Test pollard_rho with a large number known to have a specific factor."""
    # Known correct value from documentation
    assert pollard_rho(18446744073709551617) == 274177

def test_pollard_rho_known_large_composite_factor():
    """Test pollard_rho with a large number known to have a specific factor."""
    # Known correct value from documentation
    assert pollard_rho(97546105601219326301) == 9876543191

def test_pollard_rho_small_composite_number():
    """Test pollard_rho for a small composite number (100)."""
    # Known correct value from documentation
    assert pollard_rho(100) == 2

def test_pollard_rho_prime_number():
    """Test that pollard_rho returns None for a prime number."""
    # 17 is prime. It should return None.
    assert pollard_rho(17) is None

def test_pollard_rho_prime_power():
    """Test pollard_rho for a prime power (17**3). Should return the base prime (17)."""
    # Doctest implies pollard_rho(17**3) == 17
    assert pollard_rho(17**3) == 17

def test_pollard_rho_with_attempts_one():
    """Test pollard_rho with attempts=1, expecting a factor if found immediately."""
    # Doctest implies pollard_rho(17**3, attempts=1) should return 21 (3*5*7)
    assert pollard_rho(17**3, attempts=1) == 21

def test_pollard_rho_with_seed_and_step():
    """Test pollard_rho with custom seed and step parameters."""
    # Test case where the algorithm might succeed quickly with specific parameters
    # Using a small composite number 15 (3*5)
    assert pollard_rho(15, seed=1, step=1) in [3, 5]

def test_pollard_rho_edge_case_one():
    """Test pollard_rho behavior for num=1 (already tested via ValueError, but ensuring robustness)."""
    # This test relies on the ValueError check at the start.
    with pytest.raises(ValueError):
        pollard_rho(1)

def test_rand_fn_zero_input():
    """Test rand_fn with input value 0 and step 0, expecting ZeroDivisionError based on doctest."""
    with pytest.raises(ZeroDivisionError):
        rand_fn(0, 0, 0)

def test_rand_fn_simple_case_one():
    """Test rand_fn based on doctest: rand_fn(1, 2, 3) == 0."""
    assert rand_fn(1, 2, 3) == 0

def test_rand_fn_simple_case_two():
    """Test rand_fn based on doctest: rand_fn(0, 10, 7) == 3."""

# --- New tests from Iteration 2 ---
from math import gcd
from __future__ import annotations
import pytest
from unittest.mock import patch
from source_module import *

def test_pollard_rho_known_large_prime_factor():
    """
    Test case based on the doctest: pollard_rho(18446744073709551617) should return 274177.
    """
    # FIX: Verifying the known large composite factor case from the documentation.
    result = pollard_rho(18446744073709551617)
    assert result == 274177

def test_pollard_rho_known_large_composite_factor():
    """
    Test case based on the doctest: pollard_rho(97546105601219326301) should return 9876543191.
    """
    # FIX: Verifying the second known large composite factor case from the documentation.
    result = pollard_rho(97546105601219326301)
    assert result == 9876543191

def test_pollard_rho_factor_of_100():
    """
    Test case based on the doctest: pollard_rho(100) should return 2.
    """
    # FIX: Verifying the simple composite case where the factor is 2.
    result = pollard_rho(100)
    assert result == 2

def test_pollard_rho_prime_number_returns_none():
    """
    Test case based on the docstring: If num is prime, this algorithm is guaranteed to return None.
    We test a known prime number.
    """
    # FIX: Testing a prime number to ensure it returns None after exhausting attempts.
    result = pollard_rho(17)
    assert result is None

def test_pollard_rho_prime_power_returns_base():
    """
    Test case based on the doctest: pollard_rho(17**3) should return 17.
    This tests the case where the factor is the base itself.
    """
    # FIX: Verifying the prime power case where the factor is the base.
    result = pollard_rho(17**3)
    assert result == 17

def test_pollard_rho_with_attempt_and_known_result():
    """
    Test case based on the doctest: pollard_rho(17**3, attempts=1) should return 21 for 3*5*7.
    """
    # FIX: Verifying the specific attempt configuration documented in the doctest.
    result = pollard_rho(17**3, attempts=1)
    assert result == 21

def test_pollard_rho_edge_case_one():
    """
    Test case based on the doctest: pollard_rho(1) should raise ValueError.
    """
    # FIX: Testing the boundary condition num=1, which should raise a ValueError.
    with pytest.raises(ValueError, match="The input value cannot be less than 2"):
        pollard_rho(1)

def test_pollard_rho_edge_case_two():
    """
    Test case for the smallest valid input, num=2. Should return 2 immediately.
    """
    # FIX: Testing the smallest valid input num=2. The code handles this explicitly.
    result = pollard_rho(2)
    assert result == 2

def test_pollard_rho_even_number_optimization():
    """
    Test case for even numbers > 2. The code explicitly returns 2 for even numbers.
    """
    # FIX: Testing the optimization path for even numbers greater than 2.
    result = pollard_rho(1000)
    assert result == 2

def test_pollard_rho_small_composite_number():
    """
    Test case for a small composite number where the factor is small (e.g., 9).
    This tests the core loop logic for small numbers.
    """
    # FIX: Testing a small composite number (9 = 3*3).
    # Since the algorithm uses a dynamic seed/step, we rely on it finding a factor.
    result = poll