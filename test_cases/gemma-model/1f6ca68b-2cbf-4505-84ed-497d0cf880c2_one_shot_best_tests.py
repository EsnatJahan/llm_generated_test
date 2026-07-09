import pytest
from source_module import hailstone

def test_hailstone_base_case_one():
    """Test the hailstone sequence starting from n=1."""
    expected = [1]
    assert hailstone(1) == expected

def test_hailstone_small_odd_number():
    """Test the hailstone sequence for a small odd number (e.g., n=3)."""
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
    """Test the hailstone sequence for a small even number (e.g., n=6)."""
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

def test_hailstone_starting_at_two():
    """Test the hailstone sequence starting from n=2."""
    # 2 -> 1
    expected = [2, 1]
    assert hailstone(2) == expected

def test_hailstone_larger_number():
    """Test the hailstone sequence for a slightly larger number (n=7)."""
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

def test_hailstone_boundary_case_zero():
    """Test behavior when starting with n=0 (though typically hailstone starts >= 1)."""
    # Based on the implementation: n=0. while 0 > 1 is False. Returns [0].
    expected = [0]
    assert hailstone(0) == expected

def test_hailstone_negative_input():
    """Test behavior when starting with a negative number (n=-5)."""
    # Based on the implementation: n=-5. while -5 > 1 is False. Returns [-5].
    expected = [-5]
    assert hailstone(-5) == expected