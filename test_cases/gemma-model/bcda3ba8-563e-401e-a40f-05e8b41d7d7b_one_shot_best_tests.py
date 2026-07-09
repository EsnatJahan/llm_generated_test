from functools import reduce
import pytest
from source_module import solution

def test_solution_known_case_1():
    """Tests solution with the first known correct input case."""
    n1 = "13978431290823798458352374"
    expected = 609638400
    assert solution(n1) == expected

def test_solution_known_case_2():
    """Tests solution with the second known correct input case."""
    n2 = "13978431295823798458352374"
    expected = 2612736000
    assert solution(n2) == expected

def test_solution_known_case_3():
    """Tests solution with the third known correct input case."""
    n3 = "1397843129582379841238352374"
    expected = 209018880
    assert solution(n3) == expected

def test_solution_boundary_case_minimum_length():
    """Tests solution with the minimum required length (13 digits)."""
    # A string of exactly 13 digits
    n_min = "1234567890123"
    # The product of all 13 digits: 1*2*3*4*5*6*7*8*9*0*1*2*3 = 0 (due to 0)
    expected = 0
    assert solution(n_min) == expected

def test_solution_boundary_case_maximum_product_no_zero():
    """Tests a case where the product is maximized without a zero."""
    # 9 repeated 13 times: 9^13 = 2541865828329
    n_max_prod = "9" * 13
    expected = 2541865828329
    assert solution(n_max_prod) == expected

def test_solution_case_with_high_product_digits():
    """Tests a case designed to maximize product using large digits (9, 8, 7)."""
    # Test sequence: 9, 9, 9, 8, 9, 9, 9, 8, 9, 9, 9, 8, 9
    # Product: 9^8 * 8^3 = 43046721 * 512 = 220235421809751254540594752243 (This is too long, let's use a simpler sequence)
    
    # Test sequence: 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9 (13 nines)
    n_all_nines = "9" * 13
    expected_all_nines = 2541865828329
    assert solution(n_all_nines) == expected_all_nines

def test_solution_case_with_zero_product():
    """Tests a case containing a zero, ensuring the product is zero."""
    n_with_zero = "123456789012345"
    expected = 0
    assert solution(n_with_zero) == expected

def test_solution_case_with_mixed_digits():
    """Tests a case with a mix of small and large digits."""
    # Sequence: 9, 8, 7, 6, 5, 4, 3, 2, 1, 9, 8, 7, 6
    # Product: 9*8*7*6*5*4*3*2*1*9*8*7*6 = 13978431290823798458352374 (This is the first example string, which should yield 609638400)
    n_mixed = "9876543219876"
    # Calculation check: 9*8*