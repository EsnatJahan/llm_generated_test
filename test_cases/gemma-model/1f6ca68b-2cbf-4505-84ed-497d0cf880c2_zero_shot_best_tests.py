import pytest
from source_module import hailstone

def test_hailstone_base_case_n_is_one():
    """Test the hailstone sequence when the starting number is 1."""
    expected = [1]
    assert hailstone(1) == expected

def test_hailstone_small_odd_number():
    """Test the hailstone sequence for a small odd number (e.g., 3)."""
    # 3 -> 3*3 + 1 = 10
    # 10 -> 10/2 = 5
    # 5 -> 3*5 + 1 = 16
    # 16 -> 16/2 = 8
    # 8 -> 8/2 = 4
    # 4 -> 4/2 = 2
    # 2 -> 2/2 = 1
    expected = [3, 10, 5, 16, 8, 4, 2, 1]
    assert hailstone(3) == expected

def test_hailstone_small_even_number():
    """Test the hailstone sequence for a small even number (e.g., 6)."""
    # 6 -> 3
    # 3 -> 10
    # 10 -> 5
    # 5 -> 16
    # 16 -> 8
    # 8 -> 4
    # 4 -> 2
    # 2 -> 1
    expected = [6, 3, 10, 5, 16, 8, 4, 2, 1]
    assert hailstone(6) == expected

def test_hailstone_power_of_two():
    """Test the hailstone sequence for a power of two (e.g., 4)."""
    # 4 -> 2
    # 2 -> 1
    expected = [4, 2, 1]
    assert hailstone(4) == expected

def test_hailstone_larger_odd_number():
    """Test the hailstone sequence for a larger odd number (e.g., 7)."""
    # 7 -> 22
    # 22 -> 11
    # 11 -> 34
    # 34 -> 17
    # 17 -> 52
    # 52 -> 26
    # 26 -> 13
    # 13 -> 40
    # 40 -> 20
    # 20 -> 10
    # 10 -> 5
    # 5 -> 16
    # 16 -> 8
    # 8 -> 4
    # 4 -> 2
    # 2 -> 1
    expected = [7, 22, 11, 34, 17, 52, 26, 13, 40, 20, 10, 5, 16, 8, 4, 2, 1]
    assert hailstone(7) == expected

def test_hailstone_larger_even_number():
    """Test the hailstone sequence for a larger even number (e.g., 12)."""
    # 12 -> 6
    # 6 -> 3
    # 3 -> 10
    # 10 -> 5
    # 5 -> 16
    # 16 -> 8
    # 8 -> 4
    # 4 -> 2
    # 2 -> 1
    expected = [12, 6, 3, 10, 5, 16, 8, 4, 2, 1]
    assert hailstone(12) == expected

def test_hailstone_large_number():
    """Test the hailstone sequence for a moderately large number (e.g., 13)."""
    # 13 -> 40
    # 40 -> 20
    # 20 -> 10
    # 10 -> 5
    # 5 -> 16
    # 16 -> 8
    # 8 -> 4
    # 4 -> 2
    # 2 -> 1