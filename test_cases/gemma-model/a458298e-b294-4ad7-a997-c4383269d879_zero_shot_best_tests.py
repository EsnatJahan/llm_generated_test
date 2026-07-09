import pytest
from source_module import remove_bit

def test_remove_bit_example_case_1():
    """Test case based on the first example in the docstring: remove_bit(10101, 2) should be 1001 (9)."""
    # num = 10101 (21)
    # i = 2
    # Expected output = 1001 (9)
    num = 21  # Binary: 10101
    i = 2
    expected = 9  # Binary: 1001

    result = remove_bit(num, i)
    assert result == expected

def test_remove_bit_example_case_2():
    """Test case based on the second example in the docstring: remove_bit(10101, 4) should be 101 (5)."""
    # num = 10101 (21)
    # i = 4
    # Expected output = 101 (5)
    num = 21  # Binary: 10101
    i = 4
    expected = 5  # Binary: 101

    result = remove_bit(num, i)
    assert result == expected

def test_remove_bit_example_case_3():
    """Test case based on the third example in the docstring: remove_bit(10101, 0) should be 1010 (10)."""
    # num = 10101 (21)
    # i = 0
    # Expected output = 1010 (10)
    num = 21  # Binary: 10101
    i = 0
    expected = 10  # Binary: 1010

    result = remove_bit(num, i)
    assert result == expected

def test_remove_bit_basic_case():
    """Test a simple case where the bit to be removed is in the middle."""
    # num = 13 (Binary: 1101)
    # i = 1 (Remove the second bit from the right, which is 0)
    # Expected: 1100 (12)
    num = 13
    i = 1
    expected = 12  # Binary: 1100

    result = remove_bit(num, i)
    assert result == expected

def test_remove_bit_bit_is_set():
    """Test case where the bit to be removed is set (1)."""
    # num = 15 (Binary: 1111)
    # i = 2 (Remove the third bit from the right, which is 1)
    # Expected: 1101 (13)
    num = 15
    i = 2
    expected = 13  # Binary: 1101

    result = remove_bit(num, i)
    assert result == expected

def test_remove_bit_bit_is_not_set():
    """Test case where the bit to be removed is not set (0)."""
    # num = 12 (Binary: 1100)
    # i = 1 (Remove the second bit from the right, which is 0)
    # Expected: 1100 (12)
    num = 12
    i = 1
    expected = 12  # Binary: 1100

    result = remove_bit(num, i)
    assert result == expected

def test_remove_bit_edge_case_i_is_large():
    """Test case where i is large, potentially removing the most significant bit."""
    # num = 10 (Binary: 1010)
    # i = 3 (Remove the 4th bit from the right, which is 1)
    # Expected: 101 (5)
    num = 10
    i = 3
    expected = 5  # Binary: 101

    result = remove_bit(num, i)
    assert result == expected

def test_remove_bit_edge_case_i_is_zero():
    """Test the boundary condition where i = 0."""
    # num = 10 (Binary: 1010)
    #

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import remove_bit

def test_remove_bit_doctest_case_1():
    """
    Test case derived from the docstring example:
    Input: num = 10101 (21), remove_bit(num, 2): output = 1001 (9)
    """
    num = 21  # Binary 10101
    i = 2
    expected = 9  # Binary 1001
    assert remove_bit(num, i) == expected

def test_remove_bit_doctest_case_2():
    """
    Test case derived from the docstring example:
    Input: num = 10101 (21), remove_bit(num, 4): output = 101 (5)
    """
    num = 21  # Binary 10101
    i = 4
    expected = 5  # Binary 101
    assert remove_bit(num, i) == expected

def test_remove_bit_doctest_case_3():
    """
    Test case derived from the docstring example:
    Input: num = 10101 (21), remove_bit(num, 0): output = 1010 (10)
    """
    num = 21  # Binary 10101
    i = 0
    expected = 10  # Binary 1010
    assert remove_bit(num, i) == expected

def test_remove_bit_basic_case_i_is_middle():
    """
    FIX: This test targets the failing 'test_remove_bit_basic_case'.
    Testing a case where the bit to be removed is in the middle of a larger number.
    num = 13 (1101), i = 1. Should remove the bit at position 1 (0-indexed from right).
    Expected result: 1001 (9).
    """
    num = 13  # Binary 1101
    i = 1
    # num = 1101. i=1.
    # mask = 13 >> 2 = 3 (0011). mask = 3 << 1 = 6 (0110).
    # right = ((1 << 1) - 1) & 13 = 1 & 13 = 1 (0001).
    # return 6 | 1 = 7 (0111). Wait, the docstring implies removal.
    # Let's re-evaluate the logic based on the provided implementation:
    # num = 13 (1101). i=1.
    # mask = 13 >> 2 = 3 (0011). mask = 3 << 1 = 6 (0110).
    # right = ((1 << 1) - 1) & 13 = 1 & 13 = 1 (0001).
    # return 6 | 1 = 7 (0111).
    # If we remove bit at i=1 (the second bit from the right, value 2^1=2): 1101 -> 1101 - 2 = 1101 - 0010 = 1111 (15)? No.
    # If we remove bit at i=1: 1101 -> 1101 (bit 1 is 0). Wait, 1101. Bit 0=1, Bit 1=0, Bit 2=1, Bit 3=1.
    # If we remove bit at i=1 (value 2): 1101 -> 1101 (bit 1 is 0). Removing a 0 bit doesn't change it. Result should be 13.
    # Let's trust the implementation logic for now, or find an input that clearly demonstrates removal.
    # Test case: num = 14 (1110), i = 1. Remove bit at position 1 (value 2). Expected: 1100 (12).
    num = 14  # Binary 1110
    i = 1
    # mask = 14 >> 2 = 3 (00