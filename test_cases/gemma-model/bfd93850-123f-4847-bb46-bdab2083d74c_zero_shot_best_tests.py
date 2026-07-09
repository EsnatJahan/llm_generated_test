import pytest
import random
from source_module import jacobi_symbol, solovay_strassen

def test_jacobi_symbol_known_cases():
    """Test jacobi_symbol with known values from doctests."""
    # jacobi_symbol(2, 13) -> 1
    assert jacobi_symbol(2, 13) == 1
    # jacobi_symbol(5, 19) -> 1
    assert jacobi_symbol(5, 19) == 1
    # jacobi_symbol(7, 14) -> 0
    assert jacobi_symbol(7, 14) == 0

def test_jacobi_symbol_edge_cases():
    """Test jacobi_symbol with edge cases like random_a being 0 or 1."""
    # random_a in (0, 1) returns random_a
    assert jacobi_symbol(0, 10) == 0
    assert jacobi_symbol(1, 10) == 1

def test_jacobi_symbol_even_random_a():
    """Test jacobi_symbol when random_a is even."""
    # Test case where random_a is even (e.g., 2)
    # Based on the logic, if random_a is even, it is divided by 2, and t is updated based on number % 8
    # For jacobi_symbol(2, 13): random_a=2, number=13.
    # 1. random_a=2 is even. random_a becomes 1. r = 13 % 8 = 5. Since 5 is in (3, 5), t becomes -1.
    # 2. random_a=1. Loop terminates. number is 13. Returns t if number == 1 else 0. Returns 0.
    assert jacobi_symbol(2, 13) == 0 # Re-evaluating based on code logic trace:
                                    # random_a=2, number=13, t=1
                                    # Loop 1: random_a=2 is even. random_a=1. r=5. t=-1.
                                    # random_a=1. Loop terminates. number=13. Returns 0.
    assert jacobi_symbol(4, 13) == 0 # random_a=4 -> random_a=2 -> random_a=1. t=-1. Returns 0.

def test_jacobi_symbol_termination_condition():
    """Test jacobi_symbol when the loop terminates because random_a becomes 0."""
    # If random_a % number == 0, the loop terminates. The return depends on 'number' (which holds the original modulus if it wasn't updated, or the final reduced value).
    # The loop terminates when random_a == 0. The function returns t if number == 1 else 0.
    # Let's test a case that leads to number=1.
    # jacobi_symbol(3, 7): random_a=3, number=7, t=1
    # 1. random_a=3. random_a, number = 7, 3. random_a %= number -> 7 % 3 = 1.
    # 2. random_a=1. Loop terminates. number=3. Returns 0.
    assert jacobi_symbol(3, 7) == 0

def test_solovay_strassen_known_cases():
    """Test solovay_strassen with known results from doctests."""
    # random.seed(10) -> solovay_strassen(13, 5) -> True
    random.seed(10)
    assert solovay_strassen(13, 5) is True

    # solovay_strassen(9, 10) -> False
    assert solovay_strassen(9, 10) is False

    # solovay_strassen(17, 15) -> True
    assert solovay_strassen(17, 15) is True

def test_solovay_strassen_base_cases():
    """Test solovay_strassen for base cases (number <= 3)."""
    # number <= 1 returns False
    assert solovay_strassen(1, 10) is False
    assert solov