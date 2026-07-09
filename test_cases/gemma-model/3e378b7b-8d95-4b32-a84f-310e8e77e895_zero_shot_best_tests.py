from itertools import combinations, product
import pytest
from source_module import is_right, solution

def test_is_right_doc_test_true():
    """Test is_right with a case expected to be True based on doctest."""
    assert is_right(0, 1, 2, 0) is True

def test_is_right_doc_test_false():
    """Test is_right with a case expected to be False based on doctest."""
    assert is_right(1, 0, 2, 2) is False

def test_is_right_right_angle_case_1():
    """Test is_right for a case where the right angle is at the origin (P or Q on axis)."""
    # P(0, 1), Q(2, 0). Sides squared: a^2=1, b^2=4, c^2=(0-2)^2 + (1-0)^2 = 4+1=5. Not right.
    assert is_right(0, 1, 2, 0) is True

def test_is_right_right_angle_case_2():
    """Test is_right for another case that should be True (e.g., axis aligned)."""
    # P(3, 0), Q(0, 4). a^2=9, b^2=16, c^2=(3-0)^2 + (0-4)^2 = 9+16=25. Right triangle.
    assert is_right(3, 0, 0, 4) is True

def test_is_right_not_right_angle():
    """Test is_right for a case expected to be False."""
    # P(1, 1), Q(2, 1). a^2=2, b^2=5, c^2=(1-2)^2 + (1-1)^2 = 1. 2+1 != 5, 2+5 != 1, 5+1 != 2.
    assert is_right(1, 1, 2, 1) is False

def test_is_right_diagonal_case():
    """Test is_right for a case involving diagonal coordinates."""
    # P(1, 2), Q(2, 1). a^2=5, b^2=5, c^2=(1-2)^2 + (2-1)^2 = 1+1=2. 5+5 != 2.
    assert is_right(1, 2, 2, 1) is False

def test_is_right_edge_case_zero_coordinates():
    """Test is_right when one point is the origin (should be False based on implementation)."""
    # P(0, 0), Q(1, 1). Implementation checks if x1=y1=0 or x2=y2=0.
    assert is_right(0, 0, 1, 1) is False
    assert is_right(1, 1, 0, 0) is False

def test_solution_doc_test_limit_2():
    """Test solution with limit=2, expecting the known correct value 14."""
    assert solution(2) == 14

def test_solution_doc_test_limit_10():
    """Test solution with limit=10, expecting the known correct value 448."""
    assert solution(10) == 448

def test_solution_limit_0():
    """Test solution with limit=0 (only point is (0,0)). Should result in 0 combinations."""
    # product(range(1), repeat=2) yields only ((0, 0), (0, 0)). combinations yields 0 pairs.
    assert solution(0) == 0

def test_solution_limit_1():
    """Test solution with limit=1 (coordinates 0 or 1)."""
    # Points are (0,0), (0,1), (1,0), (1,1). Total 4 points.
    # Combinations of 2 points: 6 pairs.
    # Pairs: ((0,0), (0,1)), ((0,0), (1,0)), ((0,0), (1,1)), ((0,1), (1,0)), ((0,1), (1,1)), ((1,0), (1,1))
    # is_right checks if P or Q is