import pytest
from source_module import swap_pair

def test_swap_pair_example_1():
    """Test swap_pair with the first example provided in the docstring (22 -> 41)."""
    # 22 in binary is 010110
    # Expected result is 41 in binary, which is 101001
    # Let's trace the logic:
    # num = 22 (00010110)
    # 'AAAAAAAA' (10101010...): num & 0xAA = 00010110 & 10101010 = 00000010 (2)
    # odd = 2 >> 1 = 1
    # '55555555' (01010101...): num & 0x55 = 00010110 & 01010101 = 00010100 (20)
    # even = 20 << 1 = 40
    # result = 1 | 40 = 41
    assert swap_pair(22) == 41

def test_swap_pair_example_2():
    """Test swap_pair with the second example provided in the docstring (10 -> 5)."""
    # 10 in binary is 00001010
    # Expected result is 5 in binary, which is 0101
    # Let's trace the logic:
    # num = 10 (00001010)
    # 'AAAAAAAA' (10101010...): num & 0xAA = 00001010 & 10101010 = 00001010 (10)
    # odd = 10 >> 1 = 5
    # '55555555' (01010101...): num & 0x55 = 00001010 & 01010101 = 00000000 (0)
    # even = 0 << 1 = 0
    # result = 5 | 0 = 5
    assert swap_pair(10) == 5

def test_swap_pair_zero():
    """Test swap_pair with input 0."""
    # num = 0
    # odd = (0 & 0xAA) >> 1 = 0
    # even = (0 & 0x55) << 1 = 0
    # result = 0 | 0 = 0
    assert swap_pair(0) == 0

def test_swap_pair_all_ones():
    """Test swap_pair with an input where all relevant bits are set (e.g., 0xFF)."""
    # num = 0xFF (11111111)
    # 'AAAAAAAA' (10101010...): 0xFF & 0xAA = 0xAA (10101010)
    # odd = 0xAA >> 1 = 0x55 (01010101)
    # '55555555' (01010101...): 0xFF & 0x55 = 0x55 (01010101)
    # even = 0x55 << 1 = 0xAA (10101010)
    # result = 0x55 | 0xAA = 0xFF
    assert swap_pair(0xFF) == 0xFF

def test_swap_pair_mixed_bits():
    """Test swap_pair with a number that has both odd and even bits set."""
    # num = 0b11010101 (213)
    # Binary: 1101 0101
    # 'AAAAAAAA' (10101010): 1101 0101 & 1010 1010 = 1000 0000 (128)
    # odd = 128