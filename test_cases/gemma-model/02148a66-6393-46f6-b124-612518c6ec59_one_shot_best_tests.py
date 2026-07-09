import pytest
from source_module import valid_coloring, util_color, color

def test_valid_coloring_true_case_from_doctest():
    """Tests valid_coloring when the constraint is satisfied (color=1)."""
    neighbours = [0, 1, 0, 1, 0]
    colored_vertices = [0, 2, 1, 2, 0]
    color = 1
    assert valid_coloring(neighbours, colored_vertices, color) is True

def test_valid_coloring_false_case_from_doctest():
    """Tests valid_coloring when the constraint is violated (color=2)."""
    neighbours = [0, 1, 0, 1, 0]
    colored_vertices = [0, 2, 1, 2, 0]
    color = 2
    assert valid_coloring(neighbours, colored_vertices, color) is False

def test_valid_coloring_no_conflicts():
    """Tests valid_coloring where no neighbor has the same color."""
    neighbours = [0, 1, 0]
    colored_vertices = [1, 2, 1]
    color = 1
    # Neighbor 0 has color 1 (conflict) -> Should be False
    assert valid_coloring(neighbours, colored_vertices, color) is False

    color = 2
    # Neighbor 0 has color 1, Neighbor 2 has color 1. No neighbor has color 2. -> Should be True
    assert valid_coloring(neighbours, colored_vertices, color) is True

def test_valid_coloring_empty_neighbours():
    """Tests valid_coloring when the list of neighbours is empty."""
    neighbours = []
    colored_vertices = []
    color = 0
    # If there are no neighbours, the condition "any( ... )" is false, so not any is True.
    assert valid_coloring(neighbours, colored_vertices, color) is True

def test_util_color_success_case_from_doctest():
    """Tests util_color when a solution is found with max_colors=3."""
    graph = [[0, 1, 0, 0, 0],
             [1, 0, 1, 0, 1],
             [0, 1, 0, 1, 0],
             [0, 1, 1, 0, 0],
             [0, 1, 0, 0, 0]]
    max_colors = 3
    colored_vertices = [0, 1, 0, 0, 0]
    index = 3
    # Known correct value from doctest
    assert util_color(graph, max_colors, colored_vertices, index) is True

def test_util_color_failure_case_from_doctest():
    """Tests util_color when no solution is found with max_colors=2."""
    graph = [[0, 1, 0, 0, 0],
             [1, 0, 1, 0, 1],
             [0, 1, 0, 1, 0],
             [0, 1, 1, 0, 0],
             [0, 1, 0, 0, 0]]
    max_colors = 2
    colored_vertices = [0, 1, 0, 0, 0]
    index = 3
    # Known correct value from doctest
    assert util_color(graph, max_colors, colored_vertices, index) is False

def test_color_success_case_from_doctest():
    """Tests color function when max_colors=3, expecting a specific coloring."""
    graph = [[0, 1, 0, 0, 0],
             [1, 0, 1, 0, 1],
             [0, 1, 0, 1, 0],
             [0, 1, 1, 0, 0],
             [0, 1, 0, 0, 0]]
    max_colors = 3
    result = color(graph, max_colors)
    expected = [0, 1, 0, 2, 0]
    assert result == expected

# --- New tests from Iteration 2 ---
from unittest.mock import call
import pytest
from unittest.mock import patch
from source_module import valid_coloring, util_color, color

def test_valid_coloring_branch_81_to_84():
    """
    FIX: Test the branch in valid_coloring where the condition for returning False is met
    (i.e., a neighbor has the same color). This covers the path leading to line 84.
    """
    # Setup: neighbours = [0,1,0,1,0], colored_vertices = [0, 2, 1, 2, 0]
    # If color = 2, the 2nd neighbor (index 1) has colored_vertices[1] = 2.
    neighbours = [0, 1, 0, 1, 0]
    colored_vertices = [0, 2, 1, 2, 0]
    color = 2
    
    # Expected: False, because neighbor at index 1 has neighbor == 1 and colored_vertices[1] == 2 (color)
    assert valid_coloring(neighbours, colored_vertices, color) is False

def test_util_color_branch_110_to_113():
    """
    FIX: Test the recursive step in util_color where the recursive call returns True,
    leading to the successful return path (line 113).
    This ensures the successful path through the recursion is tested.
    """
    # Setup: Use the graph and coloring from the doctest where max_colors = 3 and index = 3
    graph = [
        [0, 1, 0, 0, 0],
        [1, 0, 1, 0, 1],
        [0, 1, 0, 1, 0],
        [0, 1, 1, 0, 0],
        [0, 1, 0, 0, 0]
    ]
    max_colors = 3
    colored_vertices = [-1] * 5
    index = 3
    
    # We need to mock valid_coloring to ensure the recursive call succeeds immediately
    # when the loop hits the correct color for index 3.
    with patch('source_module.valid_coloring', return_value=True) as mock_valid_coloring:
        # The function should find a color (e.g., color 2, as per doctest result [0, 1, 0, 2, 0])
        # and then the recursive call util_color(..., index=4) should return True.
        result = util_color(graph, max_colors, colored_vertices, index)
        assert result is True
        
        # Check that valid_coloring was called at least once during the process
        assert mock_valid_coloring.call_count > 0

def test_color_failure_case_edge_case():
    """
    FIX: Test the color function when max_colors is too restrictive, expecting an empty list []
    as per the doctest, ensuring the failure path returns [] instead of crashing.
    """
    # Setup: Use the graph and max_colors = 2 from the doctest
    graph = [
        [0, 1, 0, 0, 0],
        [1, 0, 1, 0, 1],
        [0, 1, 0, 1, 0],
        [0, 1, 1, 0, 0],
        [0, 1, 0, 0, 0]
    ]
    max_colors = 2
    
    # Expected: []
    result = color(graph, max_colors)
    assert result == []

def test_util_color_base_case_complete():
    """
    FIX: Test the base case of util_color where index equals the length of the graph,
    ensuring it correctly returns True. (Covers line 81/Base Case 1.1)
    """
    # Setup: Use a small graph and index equal to its size
    graph = [[0]]
    max_colors = 1
    colored_vertices = [-1]
    index = 1 # index == len(graph)
    
    # Expected: True
    assert util_color(graph, max_colors, colored_vertices, index) is True