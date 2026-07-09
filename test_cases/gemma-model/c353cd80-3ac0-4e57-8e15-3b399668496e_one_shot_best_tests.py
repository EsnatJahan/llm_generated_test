import pytest
from source_module import swap_pair

def test_swap_pair_example_1():
    """Test swap_pair with the first example: 22 (010110) -> 41 (101001)"""
    # 22 in binary is 010110
    # AAAA = 10101010 (170)
    # 22 & 170 = 010110 & 10101010 = 00001010 (10)
    # odd = 10 >> 1 = 5 (00000101)
    # 55555555 = 0101010101010101 (21845)
    # 22 & 21845 = 010110 & 0101010101010101 = 01010000 (80)
    # even = 80 << 1 = 160 (101000000)
    # Result = 5 | 160 = 165 (10100101) -- Wait, the docstring says 41 (101001). Let's re-evaluate the masks.

    # Re-evaluating masks based on the description:
    # 'AAAAAAAA' (16 bits) = 1010101010101010 (1010...10)
    # '55555555' (16 bits) = 0101010101010101 (0101...01)

    # Input num = 22 (0000000000010110)
    # odd_mask = 0xAAAAAAAA (1010...10)
    # even_mask = 0x55555555 (0101...01)

    # odd = (22 & 0xAAAAAAAA) >> 1
    # 22 (00010110) & 0xAAAAAAAA (10101010...) = 00000010 (2)
    # odd = 2 >> 1 = 1 (00000001)

    # even = (22 & 0x55555555) << 1
    # 22 (00010110) & 0x55555555 (01010101...) = 00010100 (20)
    # even = 20 << 1 = 40 (101000)

    # Result = 1 | 40 = 41 (101001). This matches the example (41).
    assert swap_pair(22) == 41

def test_swap_pair_example_2():
    """Test swap_pair with the second example: 10 (1010) -> 5 (0101)"""
    # Input num = 10 (00001010)
    # odd_mask = 0xAAAAAAAA (1010...10)
    # even_mask = 0x55555555 (0101...01)

    # odd = (10 & 0xAAAAAAAA) >> 1
    # 10 (00001010) & 0xAAAAAAAA (10101010...) = 00001010 (10)
    # odd = 10 >> 1 = 5 (0101)

    # even = (10 & 0x55555555) << 1
    # 10 (00001010) & 0x55555555 (01010101...) = 00000000 (0)
    # even = 0 << 1 = 0

    # Result = 5 | 0 =