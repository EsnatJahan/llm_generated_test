import pytest
from source_module import find_path, find_all_path, find_shortest_path

def test_find_path_simple_path():
    """Test finding a simple direct path in a graph."""
    graph = {
        'A': ['B', 'C'],
        'B': ['D'],
        'C': ['D'],
        'D': []
    }
    # Path A -> B -> D
    expected_path = ['A', 'B', 'D']
    result = find_path(graph, 'A', 'D')
    assert result == expected_path

def test_find_path_direct_path():
    """Test finding a path when start and end are directly connected."""
    graph = {
        'A': ['B'],
        'B': ['C']
    }
    expected_path = ['A', 'B']
    result = find_path(graph, 'A', 'B')
    assert result == expected_path

def test_find_path_no_path_exists():
    """Test finding a path when no path exists between nodes."""
    graph = {
        'A': ['B'],
        'B': [],
        'C': ['D'],
        'D': []
    }
    result = find_path(graph, 'A', 'C')
    assert result is None

def test_find_path_start_equals_end():
    """Test finding a path when start and end nodes are the same."""
    graph = {
        'A': ['B'],
        'B': []
    }
    expected_path = ['A']
    result = find_path(graph, 'A', 'A')
    assert result == expected_path

def test_find_path_node_not_in_graph():
    """Test finding a path when the start node is not in the graph."""
    graph = {
        'A': ['B']
    }
    result = find_path(graph, 'Z', 'B')
    assert result is None

def test_find_path_cycle_handling():
    """Test finding a path in a graph with potential cycles (should handle by checking 'node not in path')."""
    graph = {
        'A': ['B', 'C'],
        'B': ['A', 'D'],
        'C': ['D'],
        'D': []
    }
    # Path A -> C -> D
    expected_path = ['A', 'C', 'D']
    result = find_path(graph, 'A', 'D')
    assert result == expected_path

def test_find_all_path_simple_graph():
    """Test finding all simple paths in a simple graph."""
    graph = {
        'A': ['B', 'C'],
        'B': ['D'],
        'C': ['D'],
        'D': []
    }
    expected_paths = [
        ['A', 'B', 'D'],
        ['A', 'C', 'D']
    ]
    result = find_all_path(graph, 'A', 'D')
    # Since the order of paths might vary depending on iteration order, we check set equality or sorted list equality if order matters.
    # Here, we check if the set of found paths matches the expected set of paths.
    assert len(result) == 2
    assert set(tuple(p) for p in result) == set(tuple(p) for p in expected_paths)

def test_find_all_path_no_path_exists():
    """Test finding all paths when no path exists between nodes."""
    graph = {
        'A': ['B'],
        'B': [],
        'C': ['D'],
        'D': []
    }
    result = find_all_path(graph, 'A', 'C')
    assert result == []

def test_find_all_path_start_equals_end():
    """Test finding all paths when start and end nodes are the same."""
    graph = {
        'A': ['B'],
        'B': []
    }
    expected_paths = [['A']]
    result = find_all_path(graph, 'A', 'A')
    assert result == expected_paths

def test_find_all_path_graph_with_multiple_paths():
    """Test finding all paths in a graph with branching and merging."""

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import MagicMock
from source_module import find_path, find_all_path, find_shortest_path

def test_find_path_cycle_handling():
    """
    FIX: The previous test failed due to cycle handling. This test ensures that
    find_path correctly avoids cycles when searching for a path.
    """
    # Graph with a cycle: A -> B, B -> C, C -> A
    graph = {
        'A': ['B'],
        'B': ['C'],
        'C': ['A', 'D'],
        'D': []
    }
    # Test path A -> D (should be A -> B -> C -> D)
    expected_path = ['A', 'B', 'C', 'D']
    result = find_path(graph, 'A', 'D')
    assert result == expected_path

def test_find_all_path_complex_graph():
    """
    FIX: This test covers complex branching and ensures all valid paths are found,
    especially when multiple branches exist.
    """
    # Graph structure:
    # 1 -> 2, 1 -> 3
    # 2 -> 4
    # 3 -> 4, 3 -> 5
    # 4 -> 6
    # 5 -> 6
    graph = {
        1: [2, 3],
        2: [4],
        3: [4, 5],
        4: [6],
        5: [6],
        6: []
    }
    start_node = 1
    end_node = 6
    
    # Expected paths: [1, 2, 4, 6] and [1, 3, 4, 6] and [1, 3, 5, 6]
    expected_paths = [
        ['1', '2', '4', '6'],
        ['1', '3', '4', '6'],
        ['1', '3', '5', '6']
    ]
    
    result = find_all_path(graph, start_node, end_node)
    
    # Since the order of paths returned by find_all_path depends on iteration order,
    # we sort both lists of paths for deterministic comparison.
    result_sorted = sorted([sorted(p) for p in result])
    expected_sorted = sorted([sorted(p) for p in expected_paths])
    
    assert result_sorted == expected_sorted

def test_find_shortest_path_simple():
    """
    Test case for finding a straightforward shortest path.
    """
    graph = {
        'A': ['B', 'C'],
        'B': ['D'],
        'C': ['D'],
        'D': []
    }
    # Path A -> B -> D (length 3) or A -> C -> D (length 3). Should return one of them.
    result = find_shortest_path(graph, 'A', 'D')
    assert result in [['A', 'B', 'D'], ['A', 'C', 'D']]

def test_find_shortest_path_no_path_exists():
    """
    Test case where no path exists between start and end nodes.
    """
    graph = {
        'A': ['B'],
        'B': [],
        'C': ['D'],
        'D': []
    }
    # A cannot reach C or D
    result = find_shortest_path(graph, 'A', 'C')
    assert result is None

def test_find_path_start_equals_end():
    """
    Test case where the start node is the same as the end node.
    """
    graph = {
        'A': ['B'],
        'B': []
    }
    expected_path = ['A']
    result = find_path(graph, 'A', 'A')
    assert result == expected_path

def test_find_path_node_not_in_graph():
    """
    Test case where the starting node is not present in the graph keys.
    """
    graph = {
        'A': ['B']
    }
    # 'Z' is not in graph keys
    result = find_path(graph, 'Z', 'A')
    assert result is None