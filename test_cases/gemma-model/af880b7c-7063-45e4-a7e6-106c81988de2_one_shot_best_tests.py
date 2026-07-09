import pytest
from source_module import dfs_traverse, bfs_traverse, dfs_traverse_recursive

def test_dfs_traverse_simple_graph():
    """Test DFS traversal on a simple directed graph."""
    graph = {
        'A': ['B', 'C'],
        'B': ['D'],
        'C': ['D'],
        'D': []
    }
    # Starting from 'A'. DFS stack behavior (LIFO) means it explores 'C' before 'B' if graph[A] is ['B', 'C']
    # If graph[A] is ['B', 'C'], stack starts with ['C', 'B'] (or similar depending on implementation detail, but order matters for visited set)
    # The implementation pops the last element added. If graph[A] = ['B', 'C'], stack starts as ['C', 'B'] (if appended in order)
    # Let's trace: stack=[A]. Pop A. visited={A}. Push B, C. stack=[C, B]. Pop B. visited={A, B}. Push D. stack=[C, D]. Pop D. visited={A, B, D}. Pop C. visited={A, B, D, C}.
    # Expected visited: {'A', 'B', 'D', 'C'}
    expected = {'A', 'B', 'C', 'D'}
    result = dfs_traverse(graph, 'A')
    assert result == expected

def test_dfs_traverse_disconnected_graph():
    """Test DFS traversal on a graph with disconnected components."""
    graph = {
        1: [2],
        2: [1],
        3: [4],
        4: [3]
    }
    # Starting from 1. Should only visit {1, 2}
    expected = {1, 2}
    result = dfs_traverse(graph, 1)
    assert result == expected

def test_dfs_traverse_single_node():
    """Test DFS traversal starting from a node with no outgoing edges."""
    graph = {
        'X': []
    }
    expected = {'X'}
    result = dfs_traverse(graph, 'X')
    assert result == expected

def test_bfs_traverse_simple_graph():
    """Test BFS traversal on a simple graph."""
    graph = {
        'A': ['B', 'C'],
        'B': ['D'],
        'C': ['D'],
        'D': []
    }
    # Starting from 'A'. BFS queue behavior (FIFO) means it explores 'B' then 'C'.
    # Expected visited: {'A', 'B', 'C', 'D'}
    expected = {'A', 'B', 'C', 'D'}
    result = bfs_traverse(graph, 'A')
    assert result == expected

def test_bfs_traverse_disconnected_graph():
    """Test BFS traversal on a graph with disconnected components."""
    graph = {
        1: [2],
        2: [1],
        3: [4],
        4: [3]
    }
    # Starting from 1. Should only visit {1, 2}
    expected = {1, 2}
    result = bfs_traverse(graph, 1)
    assert result == expected

def test_bfs_traverse_single_node():
    """Test BFS traversal starting from a node with no outgoing edges."""
    graph = {
        'X': []
    }
    expected = {'X'}
    result = bfs_traverse(graph, 'X')
    assert result == expected

def test_dfs_traverse_recursive_simple_graph():
    """Test recursive DFS traversal on a simple graph."""
    graph = {
        'A': ['B', 'C'],
        'B': ['D'],
        'C': ['D'],
        'D': []
    }
    # Starting from 'A'. Recursive DFS explores A -> B -> D, then backtracks to A -> C -> D (D is already visited).
    # Expected visited: {'A', 'B', 'D', 'C'}
    expected = {'A', 'B', 'C', 'D'}
    result = dfs_traverse_recursive(graph, 'A')
    assert result == expected

def test_dfs_traverse_recursive_single_node():
    """Test recursive DFS traversal starting from a node with no outgoing edges."""
    graph = {
        'X': []
    }
    expected = {'X'}