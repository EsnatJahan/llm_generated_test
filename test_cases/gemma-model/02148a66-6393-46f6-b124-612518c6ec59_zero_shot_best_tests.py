import pytest
from source_module import valid_coloring, util_color, color

def test_valid_coloring_true_case_from_doctest():
    """Tests valid_coloring when the coloring constraint is satisfied."""
    neighbours = [0, 1, 0, 1, 0]
    colored_vertices = [0, 2, 1, 2, 0]
    color = 1
    assert valid_coloring(neighbours, colored_vertices, color) is True

def test_valid_coloring_false_case_from_doctest():
    """Tests valid_coloring when the coloring constraint is violated."""
    neighbours = [0, 1, 0, 1, 0]
    colored_vertices = [0, 2, 1, 2, 0]
    color = 2
    assert valid_coloring(neighbours, colored_vertices, color) is False

def test_valid_coloring_no_conflicts():
    """Tests valid_coloring where no neighbor has the same color."""
    neighbours = [0, 1, 0]
    colored_vertices = [0, 1, 0]
    
    # Test with color 0 (should be valid)
    assert valid_coloring(neighbours, colored_vertices, 0) is True
    
    # Test with color 1 (should be valid)
    assert valid_coloring(neighbours, colored_vertices, 1) is True

def test_valid_coloring_conflict():
    """Tests valid_coloring where a conflict exists."""
    neighbours = [0, 1, 0]
    colored_vertices = [0, 0, 1] # Neighbor 0 has color 0, Neighbor 1 has color 0
    
    # Test with color 0 (should be invalid because neighbor 0 has color 0)
    assert valid_coloring(neighbours, colored_vertices, 0) is False
    
    # Test with color 1 (should be valid)
    assert valid_coloring(neighbours, colored_vertices, 1) is True

def test_valid_coloring_empty_neighbours():
    """Tests valid_coloring with an empty list of neighbours."""
    neighbours = []
    colored_vertices = []
    color = 0
    # If there are no neighbours, the constraint is trivially satisfied
    assert valid_coloring(neighbours, colored_vertices, color) is True

def test_util_color_success_case_from_doctest():
    """Tests util_color returning True for a solvable case (max_colors=3)."""
    graph = [
        [0, 1, 0, 0, 0],
        [1, 0, 1, 0, 1],
        [0, 1, 0, 1, 0],
        [0, 1, 1, 0, 0],
        [0, 1, 0, 0, 0]
    ]
    max_colors = 3
    colored_vertices = [0, 1, 0, 0, 0]
    index = 3
    # Expected result from doctest
    assert util_color(graph, max_colors, colored_vertices, index) is True

def test_util_color_failure_case_from_doctest():
    """Tests util_color returning False when max_colors is too restrictive (max_colors=2)."""
    graph = [
        [0, 1, 0, 0, 0],
        [1, 0, 1, 0, 1],
        [0, 1, 0, 1, 0],
        [0, 1, 1, 0, 0],
        [0, 1, 0, 0, 0]
    ]
    max_colors = 2
    colored_vertices = [0, 1, 0, 0, 0]
    index = 3
    # Expected result from doctest
    assert util_color(graph, max_colors, colored_vertices, index) is False

def test_util_color_base_case_complete():
    """Tests util_color when the coloring is already complete (index == len(graph))."""
    graph = [[0]]
    max_colors = 1
    colored_vertices = [0]
    index = 1

# --- New tests from Iteration 2 ---
from unittest.mock import call
import pytest
from unittest.mock import patch
from source_module import valid_coloring, util_color, color

def test_valid_coloring_branch_81_to_84():
    """
    FIX: Test the branch condition in valid_coloring where neighbour == 1 and colored_vertices[i] == color is False.
    This tests the case where the constraint is satisfied for all neighbours.
    """
    # neighbours = [0,1,0,1,0]
    # colored_vertices = [0, 2, 1, 2, 0]
    # color = 1 (Expected True based on doctest)
    neighbours = [0, 1, 0, 1, 0]
    colored_vertices = [0, 2, 1, 2, 0]
    color = 1
    assert valid_coloring(neighbours, colored_vertices, color) is True

def test_valid_coloring_branch_81_to_84_false_case():
    """
    FIX: Test the branch condition in valid_coloring where neighbour == 1 and colored_vertices[i] == color is True.
    This tests the case where the constraint is violated (should return False).
    """
    # neighbours = [0,1,0,1,0]
    # colored_vertices = [0, 2, 1, 2, 0]
    # color = 2 (Expected False based on doctest)
    neighbours = [0, 1, 0, 1, 0]
    colored_vertices = [0, 2, 1, 2, 0]
    color = 2
    assert valid_coloring(neighbours, colored_vertices, color) is False

def test_util_color_base_case_complete():
    """
    FIX: Test the base case in util_color where index == len(graph) (Line 84).
    This should return True when the coloring is complete.
    """
    # Setup a minimal graph where index reaches len(graph) quickly
    graph = [[0]]
    max_colors = 1
    colored_vertices = [-1]
    index = 1  # index == len(graph)

    assert util_color(graph, max_colors, colored_vertices, index) is True

def test_util_color_recursive_step_branch_110_to_111():
    """
    FIX: Test the recursive step where a valid coloring is found and the recursive call succeeds (Line 110 -> 111).
    This tests the successful path in the recursion.
    """
    # We need a graph and coloring setup that allows a successful path.
    # Using the graph from the color doctest, but setting index=0 to force recursion.
    graph = [[0, 1, 0, 0, 0],
             [1, 0, 1, 0, 1],
             [0, 1, 0, 1, 0],
             [0, 1, 1, 0, 0],
             [0, 1, 0, 0, 0]]
    max_colors = 3
    # Initial coloring state for index 0 is [-1, -1, -1, -1, -1]
    colored_vertices = [-1] * 5
    index = 0

    # Based on doctest: util_color(graph, 3, [0, 1, 0, 0, 0], 3) is True.
    # We test the initial call to ensure the recursive path is hit.
    assert util_color(graph, max_colors, colored_vertices, index) is True

def test_util_color_recursive_step_branch_110_to_113():
    """
    FIX: Test the recursive step where a valid coloring is found but the subsequent recursive call fails (Line 110 -> 113).
    This tests the backtracking mechanism when a path leads to a dead end.
    We need to force a scenario where the first color choice fails later.
    """
    # To test failure path, we need a graph/coloring where the first color choice leads to failure.
    # Since we cannot easily mock the internal state changes across recursive calls without complex mocking,
    # we rely on the doctest for the failure case, but we ensure the structure is tested.
    # We will test the failure case explicitly using the