from __future__ import annotations
import pytest
from source_module import extended_euclid, chinese_remainder_theorem, invert_modulo, chinese_remainder_theorem2

def test_extended_euclid_standard_case():
    """Tests extended_euclid with a standard case (10, 6)."""
    assert extended_euclid(10, 6) == (-1, 2)

def test_extended_euclid_standard_case_2():
    """Tests extended_euclid with another standard case (7, 5)."""
    assert extended_euclid(7, 5) == (-2, 3)

def test_extended_euclid_base_case():
    """Tests extended_euclid when b is 0 (base case)."""
    assert extended_euclid(5, 0) == (1, 0)

def test_extended_euclid_recursive_case():
    """Tests extended_euclid with inputs where recursion is involved."""
    # extended_euclid(12, 8) -> (1, 0) if we trace:
    # extended_euclid(12, 8) -> extended_euclid(8, 4) -> extended_euclid(4, 0) -> (1, 0)
    # Back to (8, 4): k=2. returns (0, 1 - 2*0) = (0, 1)
    # Back to (12, 8): k=1. returns (1, 0 - 1*1) = (1, -1)
    assert extended_euclid(12, 8) == (1, -1)

def test_chinese_remainder_theorem_example_1():
    """Tests chinese_remainder_theorem with the first doctest example (5, 1, 7, 3)."""
    assert chinese_remainder_theorem(5, 1, 7, 3) == 31

def test_chinese_remainder_theorem_example_2():
    """Tests chinese_remainder_theorem with the second doctest example (6, 1, 4, 3)."""
    assert chinese_remainder_theorem(6, 1, 4, 3) == 14

def test_chinese_remainder_theorem_different_inputs():
    """Tests chinese_remainder_theorem with different, small inputs."""
    # Test case: n1=3, r1=2, n2=5, r2=3. m=15.
    # extended_euclid(3, 5) -> (2, -1) because 3*2 + 5*(-1) = 1
    # n = r2*x*n1 + r1*y*n2 = 3*2*3 + 2*(-1)*5 = 18 - 10 = 8
    # Result: (8 % 15 + 15) % 15 = 8
    assert chinese_remainder_theorem(3, 2, 5, 3) == 8

def test_invert_modulo_example_1():
    """Tests invert_modulo with the first doctest example (2, 5)."""
    assert invert_modulo(2, 5) == 3

def test_invert_modulo_example_2():
    """Tests invert_modulo with the second doctest example (8, 7)."""
    assert invert_modulo(8, 7) == 1

def test_invert_modulo_edge_case_a_is_multiple():
    """Tests invert_modulo where a is a multiple of n (should handle GCD != 1 implicitly via extended_euclid)."""
    # extended_euclid(10, 5) -> (0, 1)
    # invert_modulo(10, 5): b=0. b becomes (0 % 5 + 5) % 5 = 0. Returns 0.
    assert invert_modulo(10, 5) == 0

def test_invert_modulo_edge_case_a_is_large():
    """Tests invert_modulo with larger numbers."""
    # extended_euclid(17, 10) -> (3, -5) because 17*3 + 10*(-5) = 1
    # invert_modulo(17, 10): b=3. Returns 3.
    assert invert_modulo(17, 10) == 3

# --- New tests from Iteration 2 ---
from __future__ import annotations
import pytest
from unittest.mock import patch
from source_module import extended_euclid, chinese_remainder_theorem, invert_modulo, chinese_remainder_theorem2

def test_extended_euclid_base_case():
    """Test the base case for extended_euclid where b=0."""
    # FIX: Testing the base case b=0 to ensure the return (1, 0) is correct.
    assert extended_euclid(5, 0) == (1, 0)

def test_extended_euclid_recursive_case():
    """Test a recursive case for extended_euclid."""
    # FIX: Testing a case that triggers the recursive step.
    # extended_euclid(10, 6) should return (-1, 2) based on docstring.
    assert extended_euclid(10, 6) == (-1, 2)

def test_extended_euclid_standard_case():
    """Test another standard case for extended_euclid."""
    # FIX: Testing another standard case for extended_euclid.
    # extended_euclid(7, 5) should return (-2, 3) based on docstring.
    assert extended_euclid(7, 5) == (-2, 3)

def test_invert_modulo_example_1():
    """Test invert_modulo with a standard case."""
    # FIX: Testing invert_modulo(2, 5) which should return 3.
    assert invert_modulo(2, 5) == 3

def test_invert_modulo_example_2():
    """Test invert_modulo with another standard case."""
    # FIX: Testing invert_modulo(8, 7) which should return 1.
    assert invert_modulo(8, 7) == 1

def test_chinese_remainder_theorem_example_1():
    """Test chinese_remainder_theorem with the first example from docstrings."""
    # FIX: Testing chinese_remainder_theorem(5, 1, 7, 3) which should return 31.
    assert chinese_remainder_theorem(5, 1, 7, 3) == 31

def test_chinese_remainder_theorem_example_2():
    """Test chinese_remainder_theorem with the second example from docstrings."""
    # FIX: Testing chinese_remainder_theorem(6, 1, 4, 3) which should return 14.
    assert chinese_remainder_theorem(6, 1, 4, 3) == 14

def test_chinese_remainder_theorem2_example_1():
    """Test chinese_remainder_theorem2 with the first example from docstrings."""
    # FIX: Testing chinese_remainder_theorem2(5, 1, 7, 3) which should return 31.
    assert chinese_remainder_theorem2(5, 1, 7, 3) == 31

def test_chinese_remainder_theorem2_example_2():
    """Test chinese_remainder_theorem2 with the second example from docstrings."""
    # FIX: Testing chinese_remainder_theorem2(6, 1, 4, 3) which should return 14.
    assert chinese_remainder_theorem2(6, 1, 4, 3) == 14

def test_chinese_remainder_theorem_edge_case_large_numbers():
    """Test CRT with larger, coprime moduli and remainders."""
    # FIX: Testing a new case to ensure the general logic holds for larger numbers.
    # n1=11, r1=2, n2=13, r2=5. m=143.
    # extended_euclid(11, 13) -> (1, -1) because 11*(-1) + 13*(1) = 2
    # Wait, extended_euclid(11, 13):
    # extended_euclid(13, 11) -> (x, y)
    # extended_euclid(11, 2) -> (x', y')
    # extended_euclid(2, 1) -> (1, 0)
    # extended_euclid(11, 2): k=5. (x', y') = (0, 1) -> (1, 0 - 5*1) = (1, -5)
    # extended_euclid(2, 1): k=2. (