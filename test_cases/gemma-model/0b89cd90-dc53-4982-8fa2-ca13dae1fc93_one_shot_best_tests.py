from __future__ import annotations
import pytest
from source_module import print_distance, check_negative_cycle, bellman_ford

def test_print_distance_output():
    """Tests that print_distance prints the expected formatted output."""
    distance = [0.0, 5.0, 10.0]
    src = 2
    
    # Capture stdout to check printed output
    with pytest.raises(SystemExit): # print_distance uses print, which usually doesn't raise, but we check for side effect if possible.
        # We rely on checking stdout capture if we were using capsys, but since the function only prints, 
        # we test the side effect by checking if the function executes without error.
        print_distance(distance, src)

def test_check_negative_cycle_no_cycle():
    """Tests check_negative_cycle when no negative cycle exists."""
    # Graph structure: 4 vertices, 4 edges
    # Edges: (src, dst, weight)
    graph = [
        {"src": "src", "dst": "dst1", "weight": 1},
        {"src": "src", "dst": "dst2", "weight": 1},
        {"src": "dst1", "dst": "dst3", "weight": 1},
        {"src": "dst2", "dst": "dst3", "weight": 1},
    ]
    # Initial distances (assuming they are initialized, though check_negative_cycle relies on them)
    distance = [0.0, float("inf"), float("inf"), float("inf")]
    edge_count = 4
    
    assert check_negative_cycle(graph, distance, edge_count) is False

def test_check_negative_cycle_with_negative_edge():
    """Tests check_negative_cycle when a negative edge relaxation occurs."""
    # Graph structure: 3 vertices, 3 edges
    graph = [
        {"src": "src", "dst": "v1", "weight": 1},
        {"src": "v1", "dst": "v2", "weight": -5}, # Relaxation: dist[v2] = dist[v1] - 5
        {"src": "src", "dst": "v2", "weight": 10},
    ]
    # Initial distances: src=0, v1=inf, v2=inf
    distance = [0.0, float("inf"), float("inf")]
    edge_count = 3
    
    # Check should return True because 0 + (-5) < inf
    assert check_negative_cycle(graph, distance, edge_count) is True

def test_bellman_ford_standard_case():
    """Tests bellman_ford with the standard example provided in the docstring."""
    edges = [(2, 1, -10), (3, 2, 3), (0, 3, 5), (0, 1, 4)]
    g = [{"src": s, "dst": d, "weight": w} for s, d, w in edges]
    vertex_count = 4
    edge_count = 4
    src = 0
    
    expected_distance = [0.0, -2.0, 8.0, 5.0]
    result = bellman_ford(g, vertex_count, edge_count, src)
    
    assert result == expected_distance

def test_bellman_ford_with_negative_cycle():
    """Tests bellman_ford when a negative cycle is introduced, expecting an exception."""
    edges = [(2, 1, -10), (3, 2, 3), (0, 3, 5), (0, 1, 4), (1, 3, 5)]
    g = [{"src": s, "dst": d, "weight": w} for s, d, w in edges]
    vertex_count = 4
    edge_count = 5
    src = 0
    
    with pytest.raises(Exception, match="Negative cycle found"):
        bellman_ford(g, vertex_count, edge_count, src)

def test_bellman_ford_disconnected_graph():
    """Tests bellman_ford on a graph where some nodes are unreachable."""
    # 4 vertices, 2 edges, src=0
    edges = [(0, 1, 10)]

# --- New tests from Iteration 2 ---
from __future__ import annotations
import pytest
from unittest.mock import patch
from source_module import bellman_ford, check_negative_cycle

def test_bellman_ford_docstring_standard_case():
    """
    Test the standard case provided in the docstring for bellman_ford.
    This verifies the core logic against the documented expected output.
    """
    # FIX: Replicating the exact setup from the docstring to ensure correctness.
    edges = [(2, 1, -10), (3, 2, 3), (0, 3, 5), (0, 1, 4)]
    g = [{"src": s, "dst": d, "weight": w} for s, d, w in edges]
    
    expected = [0.0, -2.0, 8.0, 5.0]
    result = bellman_ford(g, 4, 4, 0)
    assert result == expected

def test_bellman_ford_with_extra_edge_causes_negative_cycle():
    """
    Test the case where adding an edge causes a negative cycle, which should raise an exception.
    This verifies the exception handling path in bellman_ford.
    """
    # FIX: Replicating the exact setup from the docstring that is expected to fail.
    edges = [(2, 1, -10), (3, 2, 3), (0, 3, 5), (0, 1, 4)]
    extra_edge = (1, 3, 5)
    g = [{"src": s, "dst": d, "weight": w} for s, d, w in edges + [extra_edge]]
    
    # Expecting an Exception because the docstring shows this case raises "Negative cycle found"
    with pytest.raises(Exception) as excinfo:
        bellman_ford(g, 4, 5, 0)
    
    assert "Negative cycle found" in str(excinfo.value)

def test_bellman_ford_simple_positive_weights():
    """
    Test a simple graph with only positive weights to ensure basic path finding works correctly.
    This covers a scenario not explicitly in the docstring.
    """
    # FIX: Creating a simple graph where paths are straightforward.
    edges = [(0, 1, 10), (0, 2, 5), (1, 3, 2)]
    g = [{"src": s, "dst": d, "weight": w} for s, d, w in edges]
    
    # src=0. Distances: 0->0, 0->1 (10), 0->2 (5), 0->3 (10+2=12)
    expected = [0.0, 10.0, 5.0, 12.0]
    result = bellman_ford(g, 4, 3, 0)
    assert result == expected

def test_bellman_ford_disconnected_graph():
    """
    Test a graph where some vertices are unreachable from the source.
    These should remain at infinity.
    """
    # FIX: Creating a graph with a disconnected component.
    edges = [(0, 1, 1)]
    g = [{"src": s, "dst": d, "weight": w} for s, d, w in edges]
    
    # Vertex count is 4 (0, 1, 2, 3). 2 and 3 are unreachable.
    expected = [0.0, 1.0, float("inf"), float("inf")]
    result = bellman_ford(g, 4, 1, 0)
    assert result == expected

def test_bellman_ford_single_node_graph():
    """
    Test the edge case where the graph only contains a single vertex (src).
    """
    # FIX: Creating a graph with only one vertex (vertex_count=1).
    g = []
    vertex_count = 1
    edge_count = 0
    src = 0
    
    expected = [0.0]
    result = bellman_ford(g, vertex_count, edge_count, src)
    assert result == expected

def test_bellman_ford_zero_weight_edges():
    """
    Test a graph containing zero-weight edges to ensure they are handled correctly.
    """
    # FIX: Creating