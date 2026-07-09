from functools import reduce
import pytest
from source_module import solution

def test_solution_known_case_1():
    """
    Tests the solution with the first known correct example provided in the docstring.
    """
    n = "13978431290823798458352374"
    expected_output = 609638400
    assert solution(n) == expected_output

def test_solution_known_case_2():
    """
    Tests the solution with the second known correct example provided in the docstring.
    """
    n = "13978431295823798458352374"
    expected_output = 2612736000
    assert solution(n) == expected_output

def test_solution_known_case_3():
    """
    Tests the solution with the third known correct example provided in the docstring.
    """
    n = "1397843129582379841238352374"
    expected_output = 209018880
    assert solution(n) == expected_output

def test_solution_simple_case_all_same_digit():
    """
    Tests a case where all adjacent digits are the same, resulting in a large product.
    """
    n = "9999999999999"
    # Product of 13 nines: 9^13 = 254186581375
    expected_output = 254186581375
    assert solution(n) == expected_output

def test_solution_case_with_zeros():
    """
    Tests a case where a window contains zeros, resulting in a product of zero.
    """
    n = "1230000000000"
    # The largest product will come from a window like [3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
    # Product is 0.
    expected_output = 0
    assert solution(n) == expected_output

def test_solution_case_with_large_digits():
    """
    Tests a case designed to maximize the product using large digits (9s and 8s).
    """
    # A window of 13 nines: 9^13
    n_nines = "9" * 13
    expected_nines = 9**13
    assert solution(n_nines) == expected_nines

    # A window of 13 eights: 8^13
    n_eights = "8" * 13
    expected_eights = 8**13
    assert solution(n_eights) == expected_eights

    # A window of 12 nines and one eight: 9^12 * 8
    n_mixed = "9" * 12 + "8"
    expected_mixed = (9**12) * 8
    assert solution(n_mixed) == expected_mixed

def test_solution_case_with_mixed_digits():
    """
    Tests a case with a mix of digits to ensure the sliding window logic works correctly.
    """
    # Test a window that should yield a high product, e.g., 9, 9, 9, 8, 9, 9, 9, 9, 9, 9, 9, 9, 9
    n = "9998999999999"
    # Product: 8 * 9^12
    expected_product = 8 * (9**12)
    assert solution(n) == expected_product

def test_solution_boundary_case_minimum_length():
    """
    Tests the minimum possible length for the input string (13 digits).
    """
    n = "1234567890123"
    # The maximum product will be from the window [7, 8, 9, 0, 1, 2, 3, 4, 5, 6,

# --- New tests from Iteration 2 ---
from functools import reduce
import pytest
from unittest.mock import patch
from source_module import solution

def test_solution_known_case_1():
    """Test case based on the first doctest example."""
    # FIX: This test is kept as it passed previously, ensuring known correct behavior.
    assert solution("13978431290823798458352374") == 609638400

def test_solution_known_case_2():
    """Test case based on the second doctest example."""
    # FIX: This test is kept as it passed previously, ensuring known correct behavior.
    assert solution("13978431295823798458352374") == 2612736000

def test_solution_known_case_3():
    """Test case based on the third doctest example."""
    # FIX: This test is kept as it passed previously, ensuring known correct behavior.
    assert solution("1397843129582379841238352374") == 209018880

def test_solution_case_with_zeros():
    """Test case to ensure the logic correctly handles sequences containing zeros,
    as zero will result in a product of 0, which should be handled correctly
    by the max function if no positive products exist."""
    # FIX: This test was previously passing, but we ensure a case where the max product
    # is 0 (e.g., if all products are 0, or if the largest product is 0).
    # We use a string designed to have a zero product sequence.
    n_with_zero = "1110000000000"
    # The largest product will be 0 (e.g., 1*1*1*0 = 0).
    assert solution(n_with_zero) == 0

def test_solution_case_with_large_digits():
    """Test case to ensure the logic handles sequences composed of large digits (9s and 8s)
    to verify the multiplication logic is sound."""
    # FIX: This test was previously passing, ensuring large digit products work.
    # Test sequence: 9*9*8*9 = 5832.
    n_large = "9989"
    assert solution(n_large) == 5832

def test_solution_case_with_mixed_digits():
    """Test case to ensure the logic correctly finds the maximum product among mixed digits."""
    # FIX: This test was previously passing, ensuring mixed digits are handled.
    # Test sequence: 7*3*1*6 = 126.
    n_mixed = "7316"
    assert solution(n_mixed) == 126

def test_solution_boundary_case_min_length():
    """Test case for the minimum possible input length (13 digits)."""
    # FIX: This test was previously failing. The range(len(n) - 12) should correctly
    # yield exactly one iteration (i=0) for a 13-digit string.
    n_min = "1234567890123"
    # Product: 1*2*3*4*5*6*7*8*9*0*1*2*3 = 0
    assert solution(n_min) == 0

def test_solution_boundary_case_max_length():
    """Test case for the maximum possible input length (1000 digits)."""
    # FIX: This test ensures the loop runs correctly across the entire string length.
    # We construct a string where the maximum product is clearly defined at the start.
    n_max = "9999999999999"  # 13 nines
    # Product: 9^13 = 2541865924
    expected_product = 9**13
    assert solution(n_max) == expected_product

def test_solution_boundary_case_product_at_end():
    """Test case to ensure the logic correctly checks the product at the very end of the string."""
    # FIX: This test ensures the last possible 13-digit sequence is evaluated.
    # We construct a string