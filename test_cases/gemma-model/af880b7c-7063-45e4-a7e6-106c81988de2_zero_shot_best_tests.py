import pytest
from source_module import dfs_traverse, bfs_traverse, dfs_traverse_recursive

def test_dfs_traverse_simple_graph():
    """Test dfs_traverse on a simple directed graph."""
    graph = {
        'A': ['B', 'C'],
        'B': ['D'],
        'C': ['D'],
        'D': []
    }
    start_node = 'A'
    # DFS explores A -> B -> D, then backtracks to A -> C (if C wasn't visited)
    # Stack behavior: [A] -> pop A, push B, C -> [B, C] -> pop C, push D -> [B, D] -> pop D, []
    # Expected visited: {'A', 'C', 'B', 'D'} (order depends on adjacency list order)
    result = dfs_traverse(graph, start_node)
    assert result == {'A', 'B', 'C', 'D'}

def test_dfs_traverse_disconnected_graph():
    """Test dfs_traverse on a graph with disconnected components."""
    graph = {
        'A': ['B'],
        'B': [],
        'X': ['Y'],
        'Y': []
    }
    start_node = 'A'
    result = dfs_traverse(graph, start_node)
    assert result == {'A', 'B'}

def test_dfs_traverse_single_node():
    """Test dfs_traverse when starting from a single node."""
    graph = {
        'A': []
    }
    start_node = 'A'
    result = dfs_traverse(graph, start_node)
    assert result == {'A'}

def test_bfs_traverse_simple_graph():
    """Test bfs_traverse on a simple directed graph."""
    graph = {
        'A': ['B', 'C'],
        'B': ['D'],
        'C': ['D'],
        'D': []
    }
    start_node = 'A'
    # BFS explores level by level: A -> [B, C] -> [D]
    result = bfs_traverse(graph, start_node)
    assert result == {'A', 'B', 'C', 'D'}

def test_bfs_traverse_disconnected_graph():
    """Test bfs_traverse on a graph with disconnected components."""
    graph = {
        'A': ['B'],
        'B': [],
        'X': ['Y'],
        'Y': []
    }
    start_node = 'A'
    result = bfs_traverse(graph, start_node)
    assert result == {'A', 'B'}

def test_bfs_traverse_single_node():
    """Test bfs_traverse when starting from a single node."""
    graph = {
        'A': []
    }
    start_node = 'A'
    result = bfs_traverse(graph, start_node)
    assert result == {'A'}

def test_dfs_traverse_recursive_simple_graph():
    """Test dfs_traverse_recursive on a simple directed graph."""
    graph = {
        'A': ['B', 'C'],
        'B': ['D'],
        'C': ['D'],
        'D': []
    }
    start_node = 'A'
    result = dfs_traverse_recursive(graph, start_node)
    assert result == {'A', 'B', 'D', 'C'} # Order depends on adjacency list order

def test_dfs_traverse_recursive_single_node():
    """Test dfs_traverse_recursive when starting from a single node."""
    graph = {
        'A': []
    }
    start_node = 'A'
    result = dfs_traverse_recursive(graph, start_node)
    assert result == {'A'}

def test_dfs_traverse_recursive_empty_graph():
    """Test dfs_traverse_recursive on an empty graph structure (assuming graph keys exist or handling missing keys gracefully)."""
    # If graph is empty, starting from 'A' might fail if 'A' is not a key.
    # We test a graph where the start node exists but has no outgoing edges.
    graph = {}
    start_node = 'A'
    # This will raise a KeyError if 'A' is not in graph, which is expected behavior for this implementation
    with pytest.raises(KeyError):
        dfs_traverse_recursive(graph, start_node)