from __future__ import annotations
import numpy
import pytest
from source_module import get_totients, has_same_digits, solution

def test_get_totients_small_input():
    """Test get_totients with a small input size (5)."""
    expected = [0, 1, 1, 2, 2]
    assert get_totients(5) == expected

def test_get_totients_larger_input():
    """Test get_totients with a slightly larger input size (10)."""
    expected = [0, 1, 1, 2, 2, 4, 2, 6, 4, 6]
    assert get_totients(10) == expected

def test_get_totients_edge_case_one():
    """Test get_totients when max_one is 1."""
    # get_totients(1) should return [0] (np.arange(1) is [0], loop range(2, 1) is empty)
    expected = [0]
    assert get_totients(1) == expected

def test_get_totients_edge_case_zero():
    """Test get_totients when max_one is 0."""
    # get_totients(0) should return [] (np.arange(0) is [], loop range(2, 0) is empty)
    expected = []
    assert get_totients(0) == expected

def test_has_same_digits_true_case():
    """Test has_same_digits when numbers are permutations of each other."""
    num1 = 123456789
    num2 = 987654321
    assert has_same_digits(num1, num2) is True

def test_has_same_digits_false_case_different_length():
    """Test has_same_digits when numbers have different lengths."""
    assert has_same_digits(123, 23) is False

def test_has_same_digits_false_case_different_frequency():
    """Test has_same_digits when digit frequencies differ."""
    # 1234566 vs 123456 (one '6' vs two '6's)
    assert has_same_digits(1234566, 123456) is False

def test_has_same_digits_false_case_different_digits():
    """Test has_same_digits when digits are different."""
    assert has_same_digits(123, 321) is True # Should be True as sorted(['1','2','3']) == sorted(['3','2','1'])
    assert has_same_digits(123, 23) is False

def test_has_same_digits_single_digit():
    """Test has_same_digits with single digits."""
    assert has_same_digits(5, 5) is True
    assert has_same_digits(5, 6) is False

def test_solution_known_value_100():
    """Test solution function with known value for max_n=100."""
    expected = 21
    assert solution(100) == expected

def test_solution_known_value_10000():
    """Test solution function with known value for max_n=10000."""
    expected = 4435
    assert solution(10000) == expected

def test_solution_small_input():
    """Test solution function with a very small input (e.g., max_n=5)."""
    # Based on get_totients(6) = [0, 1, 1, 2, 2, 4]
    # i=2, t=1. 2*0 < 1*1 (0 < 1) -> True. min_num=2, min_den=1.
    # i=3, t=2. 3*1 < 2*2 (3 < 4) -> True. min_num=3, min_den=2.
    # i=4, t=2. 4*2 < 3*2 (8 < 6) -> False.
    # Result should be 3 if we only check up to 5.
    # Let's rely on the provided doctest for 100, but test a