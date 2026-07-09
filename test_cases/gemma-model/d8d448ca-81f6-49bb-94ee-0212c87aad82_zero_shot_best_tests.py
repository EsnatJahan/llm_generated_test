import pytest
from source_module import find_path, find_all_path, find_shortest_path

def test_find_path_simple_success():
    """Test find_path finds a simple direct path."""
    graph = {
        'A': ['B', 'C'],
        'B': ['D'],
        'C': ['D'],
        'D': []
    }
    # Test path A -> B -> D
    expected_path = ['A', 'B', 'D']
    result = find_path(graph, 'A', 'D')
    assert result == expected_path

def test_find_path_direct_connection():
    """Test find_path finds a direct connection."""
    graph = {
        'A': ['B'],
        'B': ['C']
    }
    expected_path = ['A', 'B', 'C']
    result = find_path(graph, 'A', 'C')
    assert result == expected_path

def test_find_path_no_path_exists():
    """Test find_path returns None when no path exists."""
    graph = {
        'A': ['B'],
        'B': [],
        'C': ['D']
    }
    # Path from A to C does not exist
    result = find_path(graph, 'A', 'C')
    assert result is None

def test_find_path_start_equals_end():
    """Test find_path returns the path containing only the start node when start equals end."""
    graph = {
        'A': ['B']
    }
    expected_path = ['A']
    result = find_path(graph, 'A', 'A')
    assert result == expected_path

def test_find_path_node_not_in_graph():
    """Test find_path returns None if the start node is not in the graph."""
    graph = {
        'B': ['C']
    }
    result = find_path(graph, 'A', 'C')
    assert result is None

def test_find_path_cycle_handling():
    """Test find_path handles cycles correctly by avoiding revisiting nodes in the current path."""
    graph = {
        'A': ['B', 'C'],
        'B': ['A', 'D'],
        'C': ['D'],
        'D': []
    }
    # Path A -> B -> D
    expected_path = ['A', 'B', 'D']
    result = find_path(graph, 'A', 'D')
    assert result == expected_path

def test_find_all_path_simple_graph():
    """Test find_all_path finds all simple paths in a simple graph."""
    graph = {
        'A': ['B', 'C'],
        'B': ['D'],
        'C': ['D'],
        'D': []
    }
    # Paths from A to D: [A, B, D], [A, C, D]
    expected_paths = [
        ['A', 'B', 'D'],
        ['A', 'C', 'D']
    ]
    result = find_all_path(graph, 'A', 'D')
    # Since the order of paths found depends on iteration order, we check set equality or sorted list equality if order matters.
    # Based on implementation, order follows iteration order of neighbors.
    assert len(result) == 2
    assert set(tuple(p) for p in result) == set(tuple(p) for p in expected_paths)

def test_find_all_path_no_path_exists():
    """Test find_all_path returns an empty list when no path exists."""
    graph = {
        'A': ['B'],
        'B': [],
        'C': ['D']
    }
    result = find_all_path(graph, 'A', 'D')
    assert result == []

def test_find_all_path_start_equals_end():
    """Test find_all_path returns a list containing only the start node when start equals end."""
    graph = {
        'A': ['B']
    }
    expected_paths = [['A']]
    result = find_all_path(graph, 'A', 'A')
    assert result == expected_paths

# --- New tests from Iteration 2 ---
from unittest.mock import call
import pytest
from unittest.mock import patch
from source_module import find_path, find_all_path, find_shortest_path

def test_find_path_branch_30_no_connection():
    """
    FIX: Testing the branch where start != end, start is in graph, but no valid path exists from neighbors.
    This covers the case where the loop finishes without finding a path.
    """
    graph = {
        'A': ['B'],
        'B': ['C'],
        'C': []
    }
    # Test path from A to C, but C has no outgoing edges (or path doesn't exist)
    # Since find_path returns None if no path is found, we expect None.
    result = find_path(graph, 'A', 'C')
    assert result is None

def test_find_all_path_branch_44_multiple_paths():
    """
    FIX: Testing the branch where multiple paths exist from a node, ensuring all branches are explored.
    This covers the logic where newpaths are collected from recursive calls.
    """
    graph = {
        'A': ['B', 'C'],
        'B': ['D'],
        'C': ['D'],
        'D': []
    }
    expected = [['A', 'B', 'D'], ['A', 'C', 'D']]
    result = find_all_path(graph, 'A', 'D')
    assert sorted(result, key=lambda x: tuple(x)) == sorted(expected, key=lambda x: tuple(x))

def test_find_all_path_branch_45_start_equals_end_returns_list():
    """
    FIX: Testing the base case where start == end, ensuring it returns a list containing the path.
    This covers the base case logic in find_all_path.
    """
    graph = {'A': []}
    result = find_all_path(graph, 'A', 'A')
    assert result == [['A']]

def test_find_all_path_branch_46_cycle_handling_prevented():
    """
    FIX: Testing the cycle handling logic within find_all_path to ensure nodes already in 'path' are skipped.
    This ensures the path finding doesn't loop infinitely.
    """
    graph = {
        'A': ['B'],
        'B': ['A', 'C'],
        'C': []
    }
    # Path A -> B -> A is blocked because 'A' is in path when checking B's neighbors.
    result = find_all_path(graph, 'A', 'C')
    assert result == [['A', 'B', 'C']]

def test_find_all_path_branch_47_path_found_from_branch():
    """
    FIX: Testing the logic where a recursive call returns paths, and these paths are correctly appended to the main list.
    This covers the loop structure where newpaths are processed.
    """
    graph = {
        'A': ['B', 'C'],
        'B': ['D'],
        'C': ['D'],
        'D': []
    }
    expected = [['A', 'B', 'D'], ['A', 'C', 'D']]
    result = find_all_path(graph, 'A', 'D')
    assert sorted(result, key=lambda x: tuple(x)) == sorted(expected, key=lambda x: tuple(x))

def test_find_all_path_branch_48_no_paths_from_branch():
    """
    FIX: Testing the case where a branch leads to no paths, ensuring it doesn't add anything to the result list.
    This covers the scenario where newpaths is an empty list.
    """
    graph = {
        'A': ['B', 'C'],
        'B': [],  # B leads nowhere
        'C': []
    }
    result = find_all_path(graph, 'A', 'D')
    assert result == []

def test_find_all_path_branch_49_path_found_via_branch():
    """
    FIX: Testing the logic where a recursive call returns a list of paths, and these paths are correctly appended.
    This covers the accumulation step when newpaths is not empty.
    """