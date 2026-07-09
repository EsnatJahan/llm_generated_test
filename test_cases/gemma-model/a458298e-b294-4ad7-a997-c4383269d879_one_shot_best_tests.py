import pytest
from source_module import remove_bit

def test_remove_bit_example_case_1():
    """Test case based on the example: num=21 (10101), remove bit at i=2 -> output=9 (1001)"""
    # num = 21 (binary 10101)
    # i = 2
    # Expected output: 9 (binary 1001)
    assert remove_bit(21, 2) == 9

def test_remove_bit_example_case_2():
    """Test case based on the example: num=21 (10101), remove bit at i=4 -> output=5 (101)"""
    # num = 21 (binary 10101)
    # i = 4
    # Expected output: 5 (binary 101)
    assert remove_bit(21, 4) == 5

def test_remove_bit_example_case_3():
    """Test case based on the example: num=21 (10101), remove bit at i=0 -> output=10 (1010)"""
    # num = 21 (binary 10101)
    # i = 0
    # Expected output: 10 (binary 1010)
    assert remove_bit(21, 0) == 10

def test_remove_bit_remove_least_significant_bit():
    """Test removing the 0th bit (LSB) of an odd number."""
    # num = 5 (binary 101). i = 0.
    # remove_bit(5, 0):
    # mask = 5 >> 1 = 2 (10)
    # mask = 2 << 0 = 2 (10)
    # right = ((1 << 0) - 1) & 5 = (1 - 1) & 5 = 0 & 5 = 0
    # return 2 | 0 = 2 (binary 10)
    assert remove_bit(5, 0) == 2

def test_remove_bit_remove_least_significant_bit_even():
    """Test removing the 0th bit (LSB) of an even number."""
    # num = 6 (binary 110). i = 0.
    # remove_bit(6, 0):
    # mask = 6 >> 1 = 3 (11)
    # mask = 3 << 0 = 3 (11)
    # right = ((1 << 0) - 1) & 6 = 0 & 6 = 0
    # return 3 | 0 = 3 (binary 11)
    assert remove_bit(6, 0) == 3

def test_remove_bit_remove_higher_bit():
    """Test removing a higher bit position."""
    # num = 13 (binary 1101). i = 2.
    # remove_bit(13, 2):
    # mask = 13 >> 3 = 1 (0001)
    # mask = 1 << 2 = 4 (0100)
    # right = ((1 << 2) - 1) & 13 = 3 & 13 = 3 (0011)
    # return 4 | 3 = 7 (binary 0111)
    assert remove_bit(13, 2) == 7

def test_remove_bit_remove_highest_bit():
    """Test removing a bit position that is too high (should result in 0 if num is small)."""
    # num = 5 (binary 101). i = 3.
    # remove_bit(5, 3):
    # mask = 5 >> 4 = 0
    # mask = 0 << 3 = 0
    # right = ((1 << 3) - 1) & 5 = 7 & 5 = 5 (101)
    # return 0 | 5 = 5
    assert remove_bit(5, 3) == 5

def test_remove_bit_zero_input():
    """Test behavior when input number is 0."""
    # num = 0

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import remove_bit

def test_remove_bit_docstring_example_case_1():
    """
    Test case based on the first example in the docstring:
    Input: num = 10101 (21)
    remove_bit(num, 2): output = 1001 (9)
    """
    # FIX: Testing the first example provided in the docstring.
    num = 21  # Binary 10101
    i = 2
    expected = 9  # Binary 1001
    assert remove_bit(num, i) == expected

def test_remove_bit_docstring_example_case_2():
    """
    Test case based on the second example in the docstring:
    remove_bit(num, 4): output = 101 (5)
    """
    # FIX: Testing the second example provided in the docstring.
    num = 21  # Binary 10101
    i = 4
    expected = 5  # Binary 101
    assert remove_bit(num, i) == expected

def test_remove_bit_docstring_example_case_3():
    """
    Test case based on the third example in the docstring:
    remove_bit(num, 0): output = 1010 (10)
    """
    # FIX: Testing the third example provided in the docstring.
    num = 21  # Binary 10101
    i = 0
    expected = 10  # Binary 1010
    assert remove_bit(num, i) == expected

def test_remove_bit_remove_least_significant_bit():
    """
    Test case to verify removing the LSB (i=0).
    If i=0, the function should effectively clear the 0th bit.
    num = 10 (1010). Removing LSB (0th bit) should yield 1010 (10) if the logic is interpreted as clearing the bit at position i.
    Let's trace: num=10 (1010), i=0.
    mask = 10 >> 1 = 5 (0101)
    mask = 5 << 0 = 5 (0101)
    right = ((1 << 0) - 1) & 10 = (1 - 1) & 10 = 0 & 10 = 0
    return 5 | 0 = 5 (0101).
    Wait, the docstring implies remove_bit(10, 0) should yield 10 (1010).
    Let's re-read the docstring example: remove_bit(10101, 0) -> 1010 (10).
    If num=10 (1010), removing bit 0 (LSB) should yield 1010 (10) if the bit at position 0 is 0, or 1011 (11) if the bit at position 0 is 1.
    If we remove bit i, we expect the result to have bit i cleared.
    num = 10 (1010). Bit 0 is 0. Removing it should yield 10 (1010).
    """
    # FIX: Testing the case where the bit to remove is 0 (LSB of 1010).
    num = 10  # Binary 1010
    i = 0
    expected = 10  # Binary 1010 (Bit 0 is already 0)
    assert remove_bit(num, i) == expected