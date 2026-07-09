import pytest
from source_module import *

def test_top_sort_recursive_simple_dag():
    """Test top_sort_recursive on a simple Directed Acyclic Graph (DAG)."""
    graph = {
        'A': ['B', 'C'],
        'B': ['D'],
        'C': ['D'],
        'D': []
    }
    # Possible valid topological sorts: [A, B, C, D] or [A, C, B, D]
    result = top_sort_recursive(graph)
    assert len(result) == 4
    assert result.index('A') < result.index('B')
    assert result.index('B') < result.index('D')
    assert result.index('C') < result.index('D')

def test_top_sort_recursive_single_node():
    """Test top_sort_recursive on a graph with a single node."""
    graph = {'A': []}
    result = top_sort_recursive(graph)
    assert result == ['A']

def test_top_sort_recursive_empty_graph():
    """Test top_sort_recursive on an empty graph."""
    graph = {}
    result = top_sort_recursive(graph)
    assert result == []

def test_top_sort_recursive_with_cycle():
    """Test top_sort_recursive raises ValueError when a cycle is present."""
    graph_cycle = {
        'A': ['B'],
        'B': ['A']
    }
    with pytest.raises(ValueError, match="cycle"):
        top_sort_recursive(graph_cycle)

def test_top_sort_recursive_complex_dag():
    """Test top_sort_recursive on a more complex DAG."""
    graph = {
        1: [2, 3],
        2: [4],
        3: [4],
        4: [5],
        5: []
    }
    result = top_sort_recursive(graph)
    assert len(result) == 5
    assert result.index(1) < result.index(2)
    assert result.index(1) < result.index(3)
    assert result.index(2) < result.index(4)
    assert result.index(3) < result.index(4)
    assert result.index(4) < result.index(5)

def test_top_sort_recursive_disconnected_components():
    """Test top_sort_recursive on a graph with disconnected components."""
    graph = {
        'A': ['B'],
        'B': [],
        'X': ['Y'],
        'Y': []
    }
    result = top_sort_recursive(graph)
    assert len(result) == 4
    assert result.index('A') < result.index('B')
    assert result.index('X') < result.index('Y')

def test_is_ready_no_dependencies():
    """Test is_ready when a node has no outgoing edges."""
    graph = {'A': [], 'B': []}
    # Since state is not passed, we rely on the function being called within a context
    # where state is initialized or managed externally. For testing is_ready in isolation,
    # we must mock or manually set the state if the function relies on it being set to BLACK.
    # However, based on the implementation, it checks if all neighbors are BLACK or non-existent.
    
    # Test case 1: Node with no neighbors (should be ready)
    # We need to simulate the state being BLACK for neighbors, or ensure neighbors don't exist.
    
    # Test case 2: Node with neighbors that are BLACK (should be ready)
    # Since is_ready relies on 'state', we must set up a state for testing.
    
    # Mocking state setup for is_ready test:
    # If a node has no outgoing edges, it should be ready.
    
    # Test case 1: Node 'A' has no outgoing edges.
    # We simulate state being BLACK for any potential neighbors (none exist).
    # Since the function checks `if len(lst) == 0: return True`, this should pass regardless of state.
    assert is_ready('A') == True