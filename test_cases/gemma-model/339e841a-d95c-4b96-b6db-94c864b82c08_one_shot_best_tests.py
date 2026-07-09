from __future__ import annotations
import pytest
import math
from source_module import minimax, main

def test_minimax_base_case_depth_equals_height():
    """Tests the base case where depth equals height, returning the score of the node."""
    scores = [10, 20]
    # Height calculation: log2(2) = 1
    height = math.log(len(scores), 2)
    # node_index = 0, is_max = True
    # Since depth (0) == height (1) is false, we need to test depth == height
    
    # Test case where depth == height
    assert minimax(1, 0, True, scores, height) == scores[0]

def test_minimax_depth_less_than_zero_raises_value_error():
    """Tests that a negative depth raises a ValueError."""
    scores = [1, 2]
    height = math.log(len(scores), 2)
    with pytest.raises(ValueError, match="Depth cannot be less than 0"):
        minimax(-1, 0, True, scores, height)

def test_minimax_empty_scores_raises_value_error():
    """Tests that empty scores list raises a ValueError."""
    height = 2.0
    with pytest.raises(ValueError, match="Scores cannot be empty"):
        minimax(0, 0, True, [], height)

def test_minimax_example_case_from_doctest_1():
    """Tests the specific example provided in the docstring."""
    scores = [90, 23, 6, 33, 21, 65, 123, 34423]
    height = math.log(len(scores), 2)
    expected_score = 65
    result = minimax(0, 0, True, scores, height)
    assert result == expected_score

def test_minimax_example_case_from_doctest_2():
    """Tests the second specific example provided in the docstring."""
    scores = [3, 5, 2, 9, 12, 5, 23, 23]
    height = math.log(len(scores), 2)
    expected_score = 12
    result = minimax(0, 0, True, scores, height)
    assert result == expected_score

def test_minimax_maximizer_turn_logic():
    """Tests the logic when is_max is True (maximizer)."""
    # Simple tree structure: depth 0 -> max(depth 1 left, depth 1 right)
    # We need a scenario where the base case is hit at depth 1.
    scores = [10, 5, 20, 15]
    # Height = log2(4) = 2
    height = 2.0
    
    # node_index 0 (root)
    # Left child index: 0*2 = 0
    # Right child index: 0*2 + 1 = 1
    
    # If we assume depth 1 is the base case (depth == height)
    # We need to adjust the structure or depth/height relationship for a clean test.
    
    # Let's test a structure where depth 1 is the leaf level (height=1)
    scores_h1 = [10, 5, 20, 15]
    height_h1 = 1.0
    
    # minimax(0, 0, True, scores_h1, height_h1) should return max(minimax(1, 0, False, ...), minimax(1, 1, False, ...))
    # Since depth (0) < height (1), it recurses.
    # At depth 1, it returns scores[0] (10) or scores[1] (5) depending on the path.
    
    # Path 1: minimax(1, 0, False, ...) -> returns scores[0] = 10
    # Path 2: minimax(1, 1, False, ...) -> returns scores[1] = 5
    # Max(10, 5) = 10
    assert minimax(0, 0, True, scores_h1, height_h1) == 10