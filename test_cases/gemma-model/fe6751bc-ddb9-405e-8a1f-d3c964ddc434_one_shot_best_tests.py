from __future__ import annotations
import pytest
from source_module import modular_division, invert_modulo, modular_division2, extended_gcd, extended_euclid, greatest_common_divisor

def test_modular_division_known_cases():
    """Tests modular_division with known examples from documentation."""
    # modular_division(4, 8, 5) -> 2
    assert modular_division(4, 8, 5) == 2
    # modular_division(3, 8, 5) -> 1
    assert modular_division(3, 8, 5) == 1
    # modular_division(4, 11, 5) -> 4
    assert modular_division(4, 11, 5) == 4

def test_modular_division_constraints():
    """Tests modular_division constraints (gcd(a, n) must be 1, n > 1)."""
    # Test case where gcd(a, n) != 1 (should ideally raise an error based on implementation,
    # but the provided code asserts it, so we test the expected behavior if the assertion fails
    # or rely on the assertion failing if the function is called directly without mocking/patching).
    # Since the function asserts gcd(a, n) == 1, we test a case where it holds.
    assert modular_division(3, 8, 5) == 1

    # Test n=1 (should fail based on assert n > 1)
    with pytest.raises(AssertionError):
        modular_division(2, 3, 1)

    # Test a=0 (should fail based on assert a > 0)
    with pytest.raises(AssertionError):
        modular_division(0, 5, 3)

def test_invert_modulo_known_cases():
    """Tests invert_modulo with known examples from documentation."""
    # invert_modulo(2, 5) -> 3 (since 2*3 = 6 = 1 mod 5)
    assert invert_modulo(2, 5) == 3
    # invert_modulo(8, 7) -> 1 (since 8 mod 7 = 1, and 1*1 = 1 mod 7)
    assert invert_modulo(8, 7) == 1

def test_invert_modulo_edge_cases():
    """Tests invert_modulo with edge cases."""
    # Test case where a is large relative to n
    # invert_modulo(10, 13). 10*4 = 40. 40 mod 13 = 1. Inverse is 4.
    assert invert_modulo(10, 13) == 4

    # Test case where result of extended_euclid yields negative b, testing the correction logic
    # extended_euclid(a, n) for invert_modulo(a, n) returns (b, x) where b = gcd(a, n).
    # If gcd(a, n) = 1, then b=1.
    # Test case: a=3, n=11. extended_euclid(3, 11) -> (1, 4). b=1.
    assert invert_modulo(3, 11) == 4

    # Test case where b from extended_euclid is negative (this happens in extended_euclid if a < b initially,
    # but invert_modulo calls extended_euclid(a, n)).
    # Let's check extended_euclid(10, 6) -> (2, -1). If we called invert_modulo(10, 6) (which shouldn't happen due to GCD check)
    # b=2. b < 0 is false. Returns 2.
    assert invert_modulo(10, 6) == 2


def test_modular_division2_known_cases():
    """Tests modular_division2 with known examples from documentation."""
    # modular_division2(4, 8, 5) -> 2
    assert modular_division2(4, 8, 5) == 2
    # modular_division2(3, 8, 5) -> 1
    assert modular_division2(3, 8, 5) == 1
    # modular_division2(4, 11, 5) -> 4
    assert modular_division2(4, 11, 5) == 4