import pytest
from source_module import find_next_square, find_next_square2

def test_find_next_square_perfect_square():
    """Test find_next_square when the input is a perfect square."""
    # If sq = 121, root = 11.0, is_integer() is True. Should return (11 + 1)**2 = 144.
    assert find_next_square(121) == 144

def test_find_next_square_non_perfect_square():
    """Test find_next_square when the input is not a perfect square."""
    # If sq = 120, root = 10.95..., is_integer() is False. Should return -1.
    assert find_next_square(120) == -1

def test_find_next_square_small_perfect_square():
    """Test find_next_square with a small perfect square (e.g., 4)."""
    # If sq = 4, root = 2.0, is_integer() is True. Should return (2 + 1)**2 = 9.
    assert find_next_square(4) == 9

def test_find_next_square_perfect_square_one_less():
    """Test find_next_square with a perfect square one less than the input (e.g., 100)."""
    # If sq = 100, root = 10.0, is_integer() is True. Should return (10 + 1)**2 = 121.
    assert find_next_square(100) == 121

def test_find_next_square_large_non_perfect_square():
    """Test find_next_square with a large non-perfect square."""
    # If sq = 1000, root approx 31.62. Should return -1.
    assert find_next_square(1000) == -1

def test_find_next_square_edge_case_one():
    """Test find_next_square with input 1 (perfect square)."""
    # If sq = 1, root = 1.0, is_integer() is True. Should return (1 + 1)**2 = 4.
    assert find_next_square(1) == 4

def test_find_next_square_edge_case_zero():
    """Test find_next_square with input 0 (perfect square)."""
    # If sq = 0, root = 0.0, is_integer() is True. Should return (0 + 1)**2 = 1.
    assert find_next_square(0) == 1

def test_find_next_square2_perfect_square():
    """Test find_next_square2 when the input is a perfect square."""
    # If sq = 121, root = 11.0. root % 1 is 0.0 (Falsey). Should return (11 + 1)**2 = 144.
    assert find_next_square2(121) == 144

def test_find_next_square2_non_perfect_square():
    """Test find_next_square2 when the input is not a perfect square."""
    # If sq = 120, root approx 10.95. root % 1 is non-zero. Should return -1.
    assert find_next_square2(120) == -1

def test_find_next_square2_edge_case_one():
    """Test find_next_square2 with input 1 (perfect square)."""
    # If sq = 1, root = 1.0. root % 1 is 0.0 (Falsey). Should return (1 + 1)**2 = 4.
    assert find_next_square2(1) == 4

def test_find_next_square2_edge_case_zero():
    """Test find_next_square2 with input 0 (perfect square)."""
    # If sq = 0, root = 0.0. root % 1 is 0.0 (Falsey). Should return (0 + 1)**2 = 1.
    assert find_next_square2(0) == 1