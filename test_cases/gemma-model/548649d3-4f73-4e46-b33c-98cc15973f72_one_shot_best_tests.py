from __future__ import annotations
import pytest
from source_module import *
from math import gcd

def test_pollard_rho_known_cases():
    """Tests pollard_rho against known results from documentation."""
    # Test case 1: Large number
    assert pollard_rho(18446744073709551617) == 274177
    # Test case 2: Another large number
    assert pollard_rho(97546105601219326301) == 9876543191
    # Test case 3: Small composite number
    assert pollard_rho(100) == 2

def test_pollard_rho_prime_input():
    """Tests that pollard_rho returns None for prime numbers."""
    # 17 is prime
    assert pollard_rho(17) is None

def test_pollard_rho_prime_power():
    """Tests that pollard_rho returns the base for prime powers (e.g., 17**3 -> 17)."""
    # pollard_rho(17**3) should return 17
    assert pollard_rho(17**3) == 17

def test_pollard_rho_with_attempts_limit():
    """Tests pollard_rho with attempts=1, expecting a specific factor."""
    # pollard_rho(17**3, attempts=1) should return 21 (3*5*7)
    assert pollard_rho(17**3, attempts=1) == 21

def test_pollard_rho_edge_case_one():
    """Tests the boundary condition where num=1, expecting ValueError."""
    with pytest.raises(ValueError, match="The input value cannot be less than 2"):
        pollard_rho(1)

def test_pollard_rho_even_number_optimization():
    """Tests the optimization for even numbers, expecting factor 2."""
    assert pollard_rho(100) == 2
    assert pollard_rho(10) == 2

def test_rand_fn_known_cases():
    """Tests rand_fn against known results from documentation."""
    # rand_fn(0, 0, 0) -> ZeroDivisionError is expected based on doctest, but we test the actual return if possible.
    # Based on doctest: rand_fn(0, 0, 0) raises ZeroDivisionError. We test the successful cases.
    
    # rand_fn(1, 2, 3) -> 0
    assert rand_fn(1, 2, 3) == 0
    
    # rand_fn(0, 10, 7) -> 3
    assert rand_fn(0, 10, 7) == 3
    
    # rand_fn(1234, 1, 17) -> 16
    assert rand_fn(1234, 1, 17) == 16

def test_rand_fn_general_case():
    """Tests rand_fn with general inputs to ensure modulo arithmetic works."""
    # Test case derived from logic: (1234^2 + 1) % 17
    # 1234 % 17 = 15
    # 15^2 + 1 = 225 + 1 = 226
    # 226 % 17 = 5 (Wait, doctest says 16 for (1234, 1, 17). Let's trust the doctest result for the specific inputs.)
    # Re-checking doctest: rand_fn(1234, 1, 17) -> 16. We rely on the implementation matching the doctest.
    assert rand_fn(1234, 1, 17) == 16
    
    # Test case derived from logic: (0^2 + 5) % 10 = 5
    assert rand_fn(0, 1, 10) == 5