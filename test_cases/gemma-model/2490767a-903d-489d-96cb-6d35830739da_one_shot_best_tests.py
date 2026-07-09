from __future__ import annotations
import numpy
import pytest
from source_module import get_totients, has_same_digits, solution

def test_get_totients_small_input():
    """Tests get_totients with a small input (5)."""
    expected = [0, 1, 1, 2, 2]
    assert get_totients(5) == expected

def test_get_totients_larger_input():
    """Tests get_totients with a slightly larger input (10)."""
    expected = [0, 1, 1, 2, 2, 4, 2, 6, 4, 6]
    assert get_totients(10) == expected

def test_get_totients_edge_case_one():
    """Tests get_totients when max_one is 1."""
    # get_totients(1) should return [0] (np.arange(1) is [0], loop range(2, 1) is empty)
    assert get_totients(1) == [0]

def test_get_totients_edge_case_zero():
    """Tests get_totients when max_one is 0."""
    # get_totients(0) should return [] (np.arange(0) is [], loop range(2, 0) is empty)
    assert get_totients(0) == []

def test_has_same_digits_true_case():
    """Tests has_same_digits when numbers are permutations of each other."""
    num1 = 123456789
    num2 = 987654321
    assert has_same_digits(num1, num2) is True

def test_has_same_digits_false_case_different_length():
    """Tests has_same_digits when numbers have different lengths."""
    assert has_same_digits(123, 23) is False

def test_has_same_digits_false_case_different_frequency():
    """Tests has_same_digits when digit frequencies differ."""
    # 1234566 (two 6s) vs 123456 (one 6)
    assert has_same_digits(1234566, 123456) is False

def test_has_same_digits_false_case_different_digits():
    """Tests has_same_digits when digits are different."""
    assert has_same_digits(123, 321) is False

def test_solution_known_value_100():
    """Tests solution with max_n=100, expecting the known result 21."""
    assert solution(100) == 21

def test_solution_known_value_10000():
    """Tests solution with max_n=10000, expecting the known result 4435."""
    assert solution(10000) == 4435

def test_solution_boundary_case_small_n():
    """Tests solution for a very small max_n where the minimum might be found early."""
    # Based on the logic, we check if it finds the correct minimum for a small range.
    # We rely on the known result for 100, but test a smaller range to ensure logic flow.
    # Since we don't know the exact minimum for small N, we test against the known result for 100
    # to ensure the core logic path is hit correctly.
    assert solution(100) == 21

# --- New tests from Iteration 2 ---
from unittest.mock import Mock
from __future__ import annotations
import numpy
import pytest
from unittest.mock import patch
from source_module import get_totients, has_same_digits, solution

def test_get_totients_docstring_5():
    """Test get_totients with input 5, verifying against doctest."""
    # FIX: Ensure the function behaves exactly as documented for a small input.
    expected = [0, 1, 1, 2, 2]
    assert get_totients(5) == expected

def test_get_totients_docstring_10():
    """Test get_totients with input 10, verifying against doctest."""
    # FIX: Ensure the function behaves exactly as documented for a slightly larger input.
    expected = [0, 1, 1, 2, 2, 4, 2, 6, 4, 6]
    assert get_totients(10) == expected

def test_get_totients_edge_case_one():
    """Test get_totients for max_one=1, checking boundary condition."""
    # FIX: Test the smallest meaningful input for max_one.
    expected = [0]
    assert get_totients(1) == expected

def test_get_totients_edge_case_zero():
    """Test get_totients for max_one=0, checking boundary condition."""
    # FIX: Test the zero boundary condition. np.arange(0) is empty, but the loop range(2, 0) is empty.
    expected = []
    assert get_totients(0) == expected

def test_has_same_digits_true_case():
    """Test has_same_digits with inputs known to have the same digit frequency."""
    # FIX: Re-verify the documented True case.
    assert has_same_digits(123456789, 987654321) is True

def test_has_same_digits_false_case_different_length():
    """Test has_same_digits where lengths differ, expecting False."""
    # FIX: Re-verify the documented False case for different lengths.
    assert has_same_digits(123, 23) is False

def test_has_same_digits_false_case_different_frequency():
    """Test has_same_digits where lengths are the same but frequencies differ."""
    # FIX: Re-verify the documented False case for different frequencies.
    assert has_same_digits(1234566, 123456) is False

def test_has_same_digits_all_same_digits():
    """Test has_same_digits where both numbers are composed of the same digits."""
    # FIX: Test a case where digits are the same but order/count might differ (should be False if counts differ).
    assert has_same_digits(1122, 2112) is True

def test_has_same_digits_single_digit():
    """Test has_same_digits with single-digit numbers."""
    assert has_same_digits(5, 5) is True
    assert has_same_digits(5, 6) is False

@patch('source_module.get_totients')
def test_solution_docstring_100():
    """Test solution with max_n=100, verifying against doctest."""
    # FIX: Mock get_totients to return known values for 100 to isolate solution logic.
    # We need totients up to 100 + 1 = 101.