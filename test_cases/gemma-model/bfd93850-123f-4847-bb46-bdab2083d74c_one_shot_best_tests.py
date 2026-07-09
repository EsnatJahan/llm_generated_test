import pytest
import random
from source_module import jacobi_symbol, solovay_strassen

def test_jacobi_symbol_known_cases():
    """Test jacobi_symbol with known values from documentation."""
    # jacobi_symbol(2, 13) -> 1
    assert jacobi_symbol(2, 13) == 1
    # jacobi_symbol(5, 19) -> 1
    assert jacobi_symbol(5, 19) == 1
    # jacobi_symbol(7, 14) -> 0
    assert jacobi_symbol(7, 14) == 0

def test_jacobi_symbol_edge_cases():
    """Test jacobi_symbol with edge cases for random_a."""
    # random_a in (0, 1) should return random_a
    assert jacobi_symbol(0, 10) == 0
    assert jacobi_symbol(1, 10) == 1

    # Test case where random_a is large, testing modulo behavior
    # Based on implementation: random_a %= number happens first if random_a >= number
    # Let number = 10. random_a = 12. random_a becomes 2.
    # jacobi_symbol(12, 10) should behave like jacobi_symbol(2, 10)
    # Since 12 % 10 = 2, we test jacobi_symbol(2, 10)
    # 2 is even, number=10. 10 % 8 = 2. t remains 1. random_a becomes 1.
    # Loop terminates. number is 1. Returns t=1.
    assert jacobi_symbol(12, 10) == 1

def test_jacobi_symbol_composite_modulus():
    """Test jacobi_symbol when the modulus is composite (14)."""
    # jacobi_symbol(7, 14) is known to be 0
    assert jacobi_symbol(7, 14) == 0

def test_solovay_strassen_known_cases():
    """Test solovay_strassen with known results from documentation."""
    # random.seed(10) -> solovay_strassen(13, 5) -> True
    random.seed(10)
    assert solovay_strassen(13, 5) is True

    # solovay_strassen(9, 10) -> False
    assert solovay_strassen(9, 10) is False

    # solovay_strassen(17, 15) -> True
    assert solovay_strassen(17, 15) is True

def test_solovay_strassen_edge_cases():
    """Test solovay_strassen with edge cases for the number being tested."""
    # number <= 1 should return False
    assert solovay_strassen(1, 10) is False
    assert solovay_strassen(0, 10) is False
    assert solovay_strassen(-5, 10) is False

    # number <= 3 should return True
    assert solovay_strassen(2, 10) is True
    assert solovay_strassen(3, 10) is True

    # Test a small composite number (e.g., 4)
    # Since the test is probabilistic, we test if it returns False often,
    # but we rely on the known behavior for small numbers if possible.
    # For 4, it should eventually return False.
    assert solovay_strassen(4, 10) is False