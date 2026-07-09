from itertools import combinations, product
import pytest
from source_module import is_right, solution

def test_is_right_known_true_case_1():
    """Test is_right with a known case that should return True."""
    # Based on doctest: is_right(0, 1, 2, 0) == True
    assert is_right(0, 1, 2, 0) is True

def test_is_right_known_false_case_1():
    """Test is_right with a known case that should return False."""
    # Based on doctest: is_right(1, 0, 2, 2) == False
    assert is_right(1, 0, 2, 2) is False

def test_is_right_right_angle_case_1():
    """Test is_right for a simple Pythagorean triple case (e.g., 3-4-5 triangle)."""
    # P(3, 0), Q(0, 4). O(0,0).
    # a^2 = 3^2 + 0^2 = 9
    # b^2 = 0^2 + 4^2 = 16
    # c^2 = (3-0)^2 + (0-4)^2 = 9 + 16 = 25
    # 9 + 16 == 25 (a^2 + b^2 == c^2) -> Should be True
    assert is_right(3, 0, 0, 4) is True

def test_is_right_right_angle_case_2():
    """Test is_right for another Pythagorean triple case."""
    # P(0, 5), Q(12, 0). O(0,0).
    # a^2 = 0^2 + 5^2 = 25
    # b^2 = 12^2 + 0^2 = 144
    # c^2 = (0-12)^2 + (5-0)^2 = 144 + 25 = 169 (13^2)
    # 25 + 144 == 169 -> Should be True
    assert is_right(0, 5, 12, 0) is True

def test_is_right_degenerate_case_p_on_axis():
    """Test is_right when P is on an axis (x1=0 or y1=0) but not the origin."""
    # P(0, 3), Q(4, 0). O(0,0).
    # a^2 = 9, b^2 = 16, c^2 = 16 + 9 = 25. Should be True.
    assert is_right(0, 3, 4, 0) is True

def test_is_right_degenerate_case_q_on_axis():
    """Test is_right when Q is on an axis (x2=0 or y2=0) but not the origin."""
    # P(3, 0), Q(0, 4). O(0,0). (Same as test_is_right_right_angle_case_1, just swapped P/Q roles)
    assert is_right(3, 0, 0, 4) is True

def test_is_right_degenerate_case_p_or_q_at_origin():
    """Test is_right when one point is the origin (should return False based on code logic)."""
    # If x1=y1=0 or x2=y2=0, it returns False.
    assert is_right(0, 0, 1, 1) is False
    assert is_right(3, 0, 0, 0) is False

def test_is_right_non_right_angle():
    """Test is_right for a configuration that should not form a right triangle."""
    # P(1, 1), Q(2, 3). O(0,0).
    # a^2 = 1^2 + 1^2 = 2
    # b^2 = 2^2 + 3^2 = 13
    # c^2 = (1-2)^2 + (1-3)^2 = (-1)^2 + (-2)^2 = 1 + 4 = 5
    # 2 + 1