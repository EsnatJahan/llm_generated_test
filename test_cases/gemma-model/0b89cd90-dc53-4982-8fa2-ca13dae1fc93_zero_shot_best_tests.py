from __future__ import annotations
import pytest
from unittest.mock import patch
from source_module import bellman_ford, check_negative_cycle

def test_bellman_ford_doc_test_standard_case():
    """
    Test the standard case provided in the docstring for bellman_ford.
    This verifies the core functionality against the known correct output.
    """
    edges = [(2, 1, -10), (3, 2, 3), (0, 3, 5), (0, 1, 4)]
    g = [{"src": s, "dst": d, "weight": w} for s, d, w in edges]
    expected = [0.0, -2.0, 8.0, 5.0]
    result = bellman_ford(g, 4, 4, 0)
    assert result == expected

def test_bellman_ford_with_extra_edge_raises_negative_cycle():
    """
    Test the case where adding an edge creates a negative cycle,
    which should raise an Exception as per the docstring.
    """
    edges = [(2, 1, -10), (3, 2, 3), (0, 3, 5), (0, 1, 4), (1, 3, 5)]
    g = [{"src": s, "dst": d, "weight": w} for s, d, w in edges]
    
    with pytest.raises(Exception, match="Negative cycle found"):
        bellman_ford(g, 4, 5, 0)

def test_bellman_ford_no_negative_cycle_simple_case():
    """
    Test a simple graph structure to ensure correct path calculation when no
    negative cycles are present.
    """
    # Graph: 0 -> 1 (weight 1), 0 -> 2 (weight 4)
    edges = [(0, 1, 1), (0, 2, 4)]
    g = [{"src": s, "dst": d, "weight": w} for s, d, w in edges]
    vertex_count = 3
    src = 0
    
    # Expected distances: [0.0, 1.0, 4.0]
    expected = [0.0, 1.0, 4.0]
    result = bellman_ford(g, vertex_count, 2, src)
    assert result == expected

def test_bellman_ford_disconnected_graph():
    """
    Test a graph where some vertices are unreachable from the source.
    These should remain at infinity.
    """
    # Graph: 0 -> 1 (weight 1)
    edges = [(0, 1, 1)]
    g = [{"src": s, "dst": d, "weight": w} for s, d, w in edges]
    vertex_count = 3
    src = 0
    
    # Expected distances: [0.0, 1.0, inf]
    result = bellman_ford(g, vertex_count, 1, src)
    assert result[0] == 0.0
    assert result[1] == 1.0
    assert result[2] == float("inf")

def test_check_negative_cycle_no_cycle():
    """
    Test check_negative_cycle when no negative cycle exists.
    This covers the path where check_negative_cycle returns False.
    """
    # Graph with no negative cycle
    graph = [
        {"src": "0", "dst": "1", "weight": 1},
        {"src": "1", "dst": "2", "weight": 1},
    ]
    distance = [0.0, 1.0, 2.0]
    edge_count = 2
    
    result = check_negative_cycle(graph, distance, edge_count)
    assert result is False

def test_check_negative_cycle_with_negative_cycle():
    """
    Test check_negative_cycle when a negative cycle is present.
    This covers the path where check_negative_cycle returns True.
    """
    # Graph setup designed to trigger a negative cycle check failure
    # Cycle: 0 -> 1 (-1), 1 -> 0 (1) -> Total weight 0 (No cycle)
    # Cycle: 0 -> 1 (-1),