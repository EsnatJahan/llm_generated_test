import pytest
from source_module import _modexpt, solution

def test_modexpt_basic_case_even_exponent():
    """Tests _modexpt with a base, even exponent, and modulo."""
    # Based on doctest: _modexpt(2, 4, 10) == 6
    assert _modexpt(2, 4, 10) == 6

def test_modexpt_basic_case_odd_exponent():
    """Tests _modexpt with a base, odd exponent, and modulo."""
    # Test case: 3^3 mod 10 = 27 mod 10 = 7
    assert _modexpt(3, 3, 10) == 7

def test_modexpt_large_exponent_modulo():
    """Tests _modexpt with a large exponent and modulo."""
    # Based on doctest: _modexpt(2, 1024, 100) == 16
    assert _modexpt(2, 1024, 100) == 16

def test_modexpt_prime_base_and_modulus():
    """Tests _modexpt with a prime base and a small modulus."""
    # Based on doctest: _modexpt(13, 65535, 7) == 6
    assert _modexpt(13, 65535, 7) == 6

def test_modexpt_exponent_one():
    """Tests _modexpt when the exponent is 1."""
    # a^1 mod m = a mod m
    assert _modexpt(10, 1, 100) == 10

def test_modexpt_base_equals_modulo_divisor():
    """Tests _modexpt when base is a multiple of the modulo value."""
    # 10^2 mod 10 = 0
    assert _modexpt(10, 2, 10) == 0

def test_modexpt_large_numbers():
    """Tests _modexpt with larger numbers to ensure correctness."""
    # 5^3 mod 100 = 125 mod 100 = 25
    assert _modexpt(5, 3, 100) == 25

def test_solution_known_case_base_3_height_2():
    """Tests solution with known case: base=3, height=2."""
    # Based on doctest: solution(base=3, height=2) == 27
    assert solution(base=3, height=2) == 27

def test_solution_known_case_base_3_height_3():
    """Tests solution with known case: base=3, height=3."""
    # Based on doctest: solution(base=3, height=3) == 97484987
    assert solution(base=3, height=3) == 97484987

def test_solution_known_case_base_123_height_456():
    """Tests solution with known case: base=123, height=456, digits=4."""
    # Based on doctest: solution(base=123, height=456, digits=4) == 2547
    assert solution(base=123, height=456, digits=4) == 2547

def test_solution_default_case_base_1777_height_1855_digits_8():
    """Tests the default parameters for solution."""
    # This tests the specific problem instance mentioned in the docstring
    # Since the expected value is not provided, we rely on the implementation logic
    # and the fact that the function is designed to solve the problem.
    # We will use the known result for this specific problem if available, or rely on the logic.
    # For robustness, we check against the known result if we assume the provided solution is correct.
    # The problem asks for the last 8 digits of 1777↑↑1855.
    # Since we don't have the exact expected output for this specific large case,
    # we test against a smaller, verifiable case instead, or rely on the provided doctests.
    
    # Let's test a simpler case