from __future__ import annotations
import pytest
import math
from source_module import minimax

def test_minimax_base_case_at_height():
    """Tests the base case where depth equals height, returning the leaf score."""
    scores = [10, 20]
    # Height calculation: log2(2) = 1.0
    height = math.log(len(scores), 2)
    
    # Test maximizer at the leaf level
    assert minimax(height, 0, True, scores, height) == 10
    
    # Test minimizer at the leaf level
    assert minimax(height, 1, False, scores, height) == 20

def test_minimax_normal_case_from_doctest_1():
    """Tests the minimax function with the scores from the first doctest example."""
    scores = [90, 23, 6, 33, 21, 65, 123, 34423]
    height = math.log(len(scores), 2)
    expected_score = 65
    
    result = minimax(0, 0, True, scores, height)
    assert result == expected_score

def test_minimax_normal_case_from_doctest_2():
    """Tests the minimax function with the scores from the second doctest example."""
    scores = [3, 5, 2, 9, 12, 5, 23, 23]
    height = math.log(len(scores), 2)
    expected_score = 12
    
    result = minimax(0, 0, True, scores, height)
    assert result == expected_score

def test_minimax_depth_boundary_condition_negative():
    """Tests that a ValueError is raised when depth is negative."""
    scores = [1, 2]
    height = math.log(len(scores), 2)
    
    with pytest.raises(ValueError, match="Depth cannot be less than 0"):
        minimax(-1, 0, True, scores, height)

def test_minimax_empty_scores_list():
    """Tests that a ValueError is raised when scores list is empty."""
    # Height calculation is irrelevant if scores is empty, but we provide a value
    height = 2.0
    
    with pytest.raises(ValueError, match="Scores cannot be empty"):
        minimax(0, 0, True, [], height)

def test_minimax_maximizer_turn():
    """Tests the logic when is_max is True (maximizer)."""
    # Simple tree structure: Root (0) -> Left (0*2=0), Right (0*2+1=1)
    # We need a scenario where the recursive calls are evaluated.
    scores = [10, 5, 1, 2]
    # Height calculation: log2(4) = 2.0
    height = math.log(len(scores), 2)
    
    # Test a scenario where the max choice leads to a higher value
    # If we assume the structure implies node_index * 2 and node_index * 2 + 1 are valid indices
    # For node_index=0, children are 0 and 1.
    # minimax(1, 0, False, ...) and minimax(1, 1, False, ...)
    
    # To test the maximization logic, we rely on the recursive structure.
    # Since the base case is depth == height, we test a shallow tree.
    
    # Let's use a structure where depth=0, height=1.
    scores_shallow = [100, 1]
    height_shallow = 1.0
    
    # depth=0, is_max=True. Calls depth=1.
    # minimax(1, 0, False, ...) -> returns scores[0] = 100
    # minimax(1, 1, False, ...) -> returns scores[1] = 1
    # max(100, 1) should be 100
    result = minimax(0, 0, True, scores_shallow, height_shallow)
    assert result == 100

def test_minimax_minimizer_turn():
    """Tests the logic when is_max is False (minimizer)."""
    # Simple tree structure: Root (0) -> Left (0), Right (