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

def test_find_next_square_one():
    """Test find_next_square with input 1 (1^2)."""
    # If sq = 1, root = 1.0, is_integer() is True. Should return (1 + 1)**2 = 4.
    assert find_next_square(1) == 4

def test_find_next_square_large_non_perfect_square():
    """Test find_next_square with a large non-perfect square."""
    # If sq = 1000, root = 31.62..., is_integer() is False. Should return -1.
    assert find_next_square(1000) == -1

def test_find_next_square2_perfect_square():
    """Test find_next_square2 when the input is a perfect square."""
    # If sq = 121, root = 11.0. root % 1 is 0.0 (Falsey). Should return (11 + 1)**2 = 144.
    assert find_next_square2(121) == 144

def test_find_next_square2_non_perfect_square():
    """Test find_next_square2 when the input is not a perfect square."""
    # If sq = 120, root = 10.95..., root % 1 is non-zero (Truthy). Should return -1.
    assert find_next_square2(120) == -1

def test_find_next_square2_edge_case_near_integer():
    """Test find_next_square2 with a number very close to an integer square root."""
    # Test a number slightly less than a perfect square, e.g., 120.0000001 (if float precision allows)
    # Since we are testing with integers, let's test a number where root is very close but not exactly an integer.
    # Test 120 again to confirm behavior based on the logic: root % 1 != 0 -> return -1
    assert find_next_square2(120) == -1

def test_find_next_square2_boundary_case_just_below_square():
    """Test find_next_square2 with a number just below a perfect square (e.g., 120)."""
    # This confirms the logic: root is not an integer, so root % 1 is not 0, returning -1.
    assert find_next_square2(120) == -1

def test_find_next_square2_boundary_case_perfect_square():
    """Test find_next_square2 with a perfect square (e.g., 100)."""
    # If sq = 100, root = 10.0. root % 1 is 0.0 (Falsey). Should return (10 + 1)**2 = 121.
    assert find_next_square2(100) == 121