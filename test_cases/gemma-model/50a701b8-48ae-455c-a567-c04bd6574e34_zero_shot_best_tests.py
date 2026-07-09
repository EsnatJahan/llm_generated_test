import pytest
from source_module import judge_circle

def test_example_1_ud_makes_circle():
    """Test case based on Example 1: Input 'UD' should return True."""
    # U: 1, D: 1, R: 0, L: 0
    # Condition: L == R (0 == 0) AND U == D (1 == 1) -> True
    assert judge_circle("UD") is True

def test_example_2_ll_does_not_make_circle():
    """Test case based on Example 2: Input 'LL' should return False."""
    # U: 0, D: 0, R: 0, L: 2
    # Condition: L == R (2 == 0) AND U == D (0 == 0) -> False
    assert judge_circle("LL") is False

def test_empty_move_sequence():
    """Test case for an empty move sequence, which should result in False."""
    # U: 0, D: 0, R: 0, L: 0
    # Condition: L == R (0 == 0) AND U == D (0 == 0) -> True (Wait, let's re-evaluate the logic for empty string)
    # If moves="", dict_moves = {'U': 0, 'D': 0, 'R': 0, 'L': 0}. Returns True.
    # A robot starting at (0,0) after 0 moves is at (0,0). This is a circle.
    assert judge_circle("") is True

def test_only_right_moves():
    """Test case with only 'R' moves, which should not form a circle."""
    # R: 3, L: 0, U: 0, D: 0
    # Condition: L == R (0 == 3) AND U == D (0 == 0) -> False
    assert judge_circle("RRR") is False

def test_only_left_moves():
    """Test case with only 'L' moves, which should not form a circle."""
    # L: 3, R: 0, U: 0, D: 0
    # Condition: L == R (3 == 0) AND U == D (0 == 0) -> False
    assert judge_circle("LLL") is False

def test_only_up_moves():
    """Test case with only 'U' moves, which should not form a circle."""
    # U: 3, D: 0, R: 0, L: 0
    # Condition: L == R (0 == 0) AND U == D (3 == 0) -> False
    assert judge_circle("UUU") is False

def test_only_down_moves():
    """Test case with only 'D' moves, which should not form a circle."""
    # D: 3, U: 0, R: 0, L: 0
    # Condition: L == R (0 == 0) AND U == D (0 == 3) -> False
    assert judge_circle("DDD") is False

def test_circle_with_mixed_moves_1():
    """Test case for a sequence that forms a circle (e.g., R, L, U, D)."""
    # R: 1, L: 1, U: 1, D: 1
    # Condition: L == R (1 == 1) AND U == D (1 == 1) -> True
    assert judge_circle("RLUD") is True

def test_circle_with_mixed_moves_2():
    """Test case for a sequence that forms a circle (e.g., R, R, L, L, U, D)."""
    # R: 2, L: 2, U: 1, D: 1
    # Condition: L == R (2 == 2) AND U == D (1 == 1) -> True
    assert judge_circle("RRLLUD") is True

def test_not_a_circle_imbalanced_horizontal():
    """Test case where horizontal moves cancel but vertical moves do not."""
    # R: 2, L: 1, U: 1, D: 0
    # Condition: L == R (1 == 2) AND U == D (1 == 0) -> False
    assert judge_circle("RR L U") is False

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import judge_circle

def test_example_1_ud_makes_circle():
    # FIX: This test checks the provided Example 1: Input: "UD", Output: true.
    # Logic check: U=1, D=1, R=0, L=0. Returns (L==R) and (U==D) -> (0==0) and (1==1) -> True.
    assert judge_circle("UD") is True

def test_example_2_ll_does_not_make_circle():
    # FIX: This test checks the provided Example 2: Input: "LL", Output: false.
    # Logic check: U=0, D=0, R=0, L=2. Returns (L==R) and (U==D) -> (2==0) and (0==0) -> False.
    assert judge_circle("LL") is False

def test_empty_move_sequence():
    # FIX: Edge case: An empty sequence.
    # Logic check: U=0, D=0, R=0, L=0. Returns (0==0) and (0==0) -> True.
    # Based on the logic, an empty sequence results in a circle (0 moves in all directions).
    assert judge_circle("") is True

def test_only_right_moves():
    # FIX: Edge case: Only 'R' moves.
    # Logic check: U=0, D=0, R=1, L=0. Returns (L==R) and (U==D) -> (0==1) and (0==0) -> False.
    assert judge_circle("RRR") is False

def test_only_left_moves():
    # FIX: Edge case: Only 'L' moves.
    # Logic check: U=0, D=0, R=0, L=3. Returns (L==R) and (U==D) -> (3==0) and (0==0) -> False.
    assert judge_circle("LLL") is False

def test_only_up_moves():
    # FIX: Edge case: Only 'U' moves.
    # Logic check: U=1, D=0, R=0, L=0. Returns (L==R) and (U==D) -> (0==0) and (1==0) -> False.
    assert judge_circle("UU") is False

def test_only_down_moves():
    # FIX: Edge case: Only 'D' moves.
    # Logic check: U=0, D=2, R=0, L=0. Returns (L==R) and (U==D) -> (0==0) and (0==2) -> False.
    assert judge_circle("DD") is False

def test_circle_with_mixed_moves_return_true():
    # FIX: Test case that should result in a circle (e.g., U followed by D).
    # Logic check: "UD" -> U=1, D=1, R=0, L=0. Returns (0==0) and (1==1) -> True.
    assert judge_circle("UD") is True

def test_circle_with_mixed_moves_return_false_imbalance():
    # FIX: Test case with mixed moves that should not return true (e.g., R and U).
    # Logic check: "RU" -> U=1, D=0, R=1, L=0. Returns (L==R) and (U==D) -> (0==1) and (1==0) -> False.
    assert judge_circle("RU") is False

def test_circle_with_mixed_moves_return_false_imbalance_2():
    # FIX: Test case with mixed moves that should not return true (e.g., R and D).
    # Logic check: "RD" -> U=0, D=1, R=1, L=0. Returns (L==R) and (U==D) -> (0==1) and (0==1) -> False.
    assert judge_circle("RD") is False