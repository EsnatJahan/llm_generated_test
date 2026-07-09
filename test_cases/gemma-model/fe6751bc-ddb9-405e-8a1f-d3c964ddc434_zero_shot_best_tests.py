from __future__ import annotations
import pytest
from source_module import modular_division, invert_modulo, modular_division2, extended_gcd, extended_euclid, greatest_common_divisor

def test_modular_division_known_cases():
    """Tests modular_division with known examples from doctests."""
    # modular_division(4,8,5) -> 2
    assert modular_division(4, 8, 5) == 2
    # modular_division(3,8,5) -> 1
    assert modular_division(3, 8, 5) == 1
    # modular_division(4, 11, 5) -> 4
    assert modular_division(4, 11, 5) == 4

def test_modular_division_edge_cases():
    """Tests modular_division with boundary conditions (e.g., large inputs, different moduli)."""
    # Test case where a=1 (gcd(1, n) = 1 is always true)
    # b/1 mod n = b mod n
    assert modular_division(1, 10, 7) == 3
    # Test case where b is large
    # b=100, a=3, n=7. 100 mod 7 = 2. We need 2 * 3^(-1) mod 7. 3^-1 mod 7 is 5 (3*5=15=1 mod 7). 2*5 = 10 = 3 mod 7.
    assert modular_division(3, 100, 7) == 3

def test_invert_modulo_known_cases():
    """Tests invert_modulo with known examples from doctests."""
    # invert_modulo(2, 5) -> 3 (since 2*3 = 6 = 1 mod 5)
    assert invert_modulo(2, 5) == 3
    # invert_modulo(8, 7) -> 1 (since 8 mod 7 = 1, and 1*1 = 1 mod 7)
    assert invert_modulo(8, 7) == 1

def test_invert_modulo_edge_cases():
    """Tests invert_modulo with edge cases."""
    # Test case where a is large but coprime to n
    # a=3, n=11. 3*4 = 12 = 1 mod 11.
    assert invert_modulo(3, 11) == 4
    # Test case where a is close to n
    # a=10, n=13. 10*4 = 40 = 1 mod 13.
    assert invert_modulo(10, 13) == 4

def test_modular_division2_known_cases():
    """Tests modular_division2 with known examples from doctests."""
    # modular_division2(4,8,5) -> 2
    assert modular_division2(4, 8, 5) == 2
    # modular_division2(3,8,5) -> 1
    assert modular_division2(3, 8, 5) == 1
    # modular_division2(4, 11, 5) -> 4
    assert modular_division2(4, 11, 5) == 4

def test_modular_division2_edge_cases():
    """Tests modular_division2 with edge cases."""
    # Test case where a=1
    # invert_modulo(1, 5) should be 1. modular_division2(1, b, n) should be b mod n.
    assert modular_division2(1, 10, 5) == 0
    # Test case where b is large
    # a=2, n=5. a^-1 = 3. b=100. (100 * 3) mod 5 = 300 mod 5 = 0.
    assert modular_division2(2, 100, 5) == 0

def test_extended_gcd_known_cases():
    """Tests extended_gcd with known examples from doctests."""
    # extended_gcd(10, 6) -> (2, -1, 2)
    assert extended_gcd(10, 6) == (2, -1, 2)
    # extended_gcd(7, 5) -> (1, -