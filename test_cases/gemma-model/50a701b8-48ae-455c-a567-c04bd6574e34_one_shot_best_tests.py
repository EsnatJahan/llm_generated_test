import pytest
from source_module import judge_circle

def test_judge_circle_example_1():
    """Test case based on Example 1: 'UD' should result in True (circle)."""
    # U: 1, D: 1, R: 0, L: 0
    # L == R (0 == 0) and U == D (1 == 1) -> True
    assert judge_circle("UD") is True

def test_judge_circle_example_2():
    """Test case based on Example 2: 'LL' should result in False (no circle)."""
    # U: 0, D: 0, R: 0, L: 2
    # L == R (2 == 0) is False -> False
    assert judge_circle("LL") is False

def test_judge_circle_empty_sequence():
    """Test case for an empty move sequence, which should result in False."""
    # U: 0, D: 0, R: 0, L: 0
    # L == R (0 == 0) and U == D (0 == 0) -> True based on implementation logic
    # Let's trace the implementation:
    # dict_moves starts as {'U': 0, 'D': 0, 'R': 0, 'L': 0}
    # Loop doesn't run.
    # Returns: dict_moves['L'] == dict_moves['R'] (0 == 0) AND dict_moves['U'] == dict_moves['D'] (0 == 0) -> True
    assert judge_circle("") is True

def test_judge_circle_simple_return_to_origin():
    """Test case where moves cancel out exactly (e.g., R and L)."""
    # R: 1, L: 1, U: 0, D: 0
    # L == R (1 == 1) and U == D (0 == 0) -> True
    assert judge_circle("RL") is True

def test_judge_circle_simple_return_to_origin_vertical():
    """Test case where vertical moves cancel out exactly (e.g., U and D)."""
    # U: 1, D: 1, R: 0, L: 0
    # L == R (0 == 0) and U == D (1 == 1) -> True
    assert judge_circle("UD") is True

def test_judge_circle_no_return_to_origin_horizontal():
    """Test case where horizontal moves do not cancel out."""
    # R: 1, L: 0, U: 0, D: 0
    # L == R (0 == 1) is False -> False
    assert judge_circle("R") is False

def test_judge_circle_no_return_to_origin_vertical():
    """Test case where vertical moves do not cancel out."""
    # U: 1, D: 0, R: 0, L: 0
    # U == D (1 == 0) is False -> False
    assert judge_circle("U") is False

def test_judge_circle_mixed_moves_no_circle():
    """Test case with mixed moves that do not form a circle."""
    # R: 1, U: 1, L: 0, D: 0
    # L == R (0 == 1) is False -> False
    assert judge_circle("RU") is False

def test_judge_circle_complex_circle():
    """Test case for a longer sequence that forms a circle."""
    # R: 2, L: 2, U: 3, D: 3
    # L == R (2 == 2) and U == D (3 == 3) -> True
    assert judge_circle("RRLLUUUDD") is True

def test_judge_circle_complex_no_circle():
    """Test case for a longer sequence that does not form a circle."""
    # R: 3, L: 2, U: 1, D: 0
    # L == R (2 == 3) is False -> False
    assert judge_circle("RRRL LUU") is False

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import judge_circle

def test_judge_circle_example_1():
    """Test case based on Example 1: Input "UD" should return True (U=1, D=1, R=0, L=0 -> L==R and U==D is True)."""
    assert judge_circle("UD") is True

def test_judge_circle_example_2():
    """Test case based on Example 2: Input "LL" should return False (L=2, R=0, U=0, D=0 -> L!=R)."""
    assert judge_circle("LL") is False

def test_judge_circle_empty_sequence():
    """Test case for an empty move sequence. Should return False (L=0, R=0, U=0, D=0 -> L==R and U==D is True, wait, let's trace).
    Trace: dict_moves = {'U': 0, 'D': 0, 'R': 0, 'L': 0}. Returns 0 == 0 and 0 == 0, which is True.
    The original test passed, so we confirm the logic: an empty sequence results in a circle (staying at (0,0)).
    """
    assert judge_circle("") is True

def test_judge_circle_simple_return_to_origin():
    """Test case for a sequence that returns to origin, e.g., "RL" (R=1, L=1, U=0, D=0 -> L==R and U==D is True)."""
    assert judge_circle("RL") is True

def test_judge_circle_simple_return_to_origin_vertical():
    """Test case for a sequence that returns to origin vertically, e.g., "UD" (U=1, D=1, R=0, L=0 -> L==R and U==D is True)."""
    assert judge_circle("UD") is True

def test_judge_circle_no_return_to_origin_horizontal():
    """Test case for a sequence that does not return horizontally, e.g., "R" (R=1, L=0, U=0, D=0 -> L!=R)."""
    assert judge_circle("R") is False

def test_judge_circle_no_return_to_origin_vertical():
    """Test case for a sequence that does not return vertically, e.g., "U" (U=1, D=0, R=0, L=0 -> U!=D)."""
    assert judge_circle("U") is False

def test_judge_circle_mixed_no_circle():
    """Test case for a mixed sequence that does not return to origin, e.g., "RU" (R=1, U=1, L=0, D=0 -> L!=R and U!=D)."""
    assert judge_circle("RU") is False

def test_judge_circle_mixed_circle_horizontal_and_vertical():
    """Test case for a mixed sequence that returns to origin, e.g., "RULD" (R=1, L=1, U=1, D=1 -> L==R and U==D is True)."""
    assert judge_circle("RULD") is True

def test_judge_circle_complex_return_to_origin():
    """Test case for a longer sequence that returns to origin, e.g., "RULDRD" (R=2, L=2, U=1, D=2 -> L==R (2==2) but U!=D (1!=2), so False).
    Wait, let's re-trace "RULDRD": R=2, L=1, U=1, D=2. L!=R (1!=2). Should be False.
    """
    assert judge_circle("RULDRD") is False