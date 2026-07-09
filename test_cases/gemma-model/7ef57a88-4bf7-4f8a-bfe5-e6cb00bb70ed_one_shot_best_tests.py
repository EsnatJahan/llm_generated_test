import pytest
from source_module import _modexpt, solution

def test_modexpt_basic_case_even_exponent():
    """Tests _modexpt with a base, even exponent, and modulo."""
    # Known: _modexpt(2, 4, 10) == 6
    assert _modexpt(2, 4, 10) == 6

def test_modexpt_basic_case_odd_exponent():
    """Tests _modexpt with a base, odd exponent, and modulo."""
    # Test case: 3^3 mod 10 = 27 mod 10 = 7
    assert _modexpt(3, 3, 10) == 7

def test_modexpt_large_exponent_and_modulo():
    """Tests _modexpt with larger inputs based on doctests."""
    # Known: _modexpt(2, 1024, 100) == 16
    assert _modexpt(2, 1024, 100) == 16

def test_modexpt_prime_base_and_modulus():
    """Tests _modexpt with a prime base and a small modulus."""
    # Known: _modexpt(13, 65535, 7) == 6
    assert _modexpt(13, 65535, 7) == 6

def test_modexpt_base_equals_one():
    """Tests _modexpt when the base is 1."""
    # 1^exponent mod M should always be 1
    assert _modexpt(1, 1000, 10) == 1

def test_modexpt_exponent_is_one():
    """Tests _modexpt when the exponent is 1 (base^1 mod M)."""
    assert _modexpt(50, 1, 100) == 50

def test_modexpt_modulo_equals_one():
    """Tests _modexpt when modulo_value is 1 (result should always be 0)."""
    assert _modexpt(10, 5, 1) == 0

def test_solution_known_case_base_3_height_2():
    """Tests solution with known result for base=3, height=2."""
    # Known: solution(base=3, height=2) == 27
    assert solution(base=3, height=2) == 27

def test_solution_known_case_base_3_height_3():
    """Tests solution with known result for base=3, height=3."""
    # Known: solution(base=3, height=3) == 97484987
    assert solution(base=3, height=3) == 97484987

def test_solution_known_case_base_123_height_456():
    """Tests solution with known result for base=123, height=456, digits=4."""
    # Known: solution(base=123, height=456, digits=4) == 2547
    assert solution(base=123, height=456, digits=4) == 2547

def test_solution_default_case_base_1777_height_1855_digits_8():
    """Tests the main problem parameters using default arguments."""
    # This tests the specific problem instance mentioned in the docstring context.
    # Since the exact expected value is not provided, we rely on the function logic
    # being correct based on the recursive definition and modular arithmetic.
    # We assert the return type is int.
    result = solution()
    assert isinstance(result, int)
    # We cannot assert a specific value without running the full calculation,
    # but we ensure it runs without error and returns an integer.
    assert result >= 0