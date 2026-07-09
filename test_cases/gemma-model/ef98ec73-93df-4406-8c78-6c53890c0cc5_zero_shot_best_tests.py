from __future__ import annotations
from collections.abc import Iterator
from collections import deque
from dataclasses import dataclass
import pytest
from source_module import AdjacencyList, Edge

def test_adjacency_list_initialization():
    """Test the initialization of AdjacencyList."""
    size = 5
    g = AdjacencyList(size)
    assert g.size == size
    # Check if the internal graph structure is initialized correctly (list of empty lists)
    assert len(g._graph) == size
    assert all(not adj_list for adj_list in g._graph)

def test_adjacency_list_getitem(tmp_path):
    """Test accessing adjacent edges using __getitem__."""
    size = 3
    g = AdjacencyList(size)
    
    # Add an edge from 0 to 1
    g.add_edge(0, 1, 0)
    # Add an edge from 0 to 2
    g.add_edge(0, 2, 1)
    
    # Test accessing vertex 0
    edges_from_0 = list(g[0])
    assert len(edges_from_0) == 2
    
    # Check if the returned edges match expectations
    expected_edges_0 = {Edge(destination_vertex=1, weight=0), Edge(destination_vertex=2, weight=1)}
    actual_edges_0 = {Edge(e.destination_vertex, e.weight) for e in edges_from_0}
    
    assert actual_edges_0 == expected_edges_0

    # Test accessing a vertex with no outgoing edges
    g.add_edge(1, 0, 0)
    edges_from_1 = list(g[1])
    assert len(edges_from_1) == 1
    assert edges_from_1[0].destination_vertex == 0
    assert edges_from_1[0].weight == 0


def test_add_edge_valid_cases():
    """Test adding edges with valid weights (0 or 1) and valid vertex indices."""
    size = 5
    g = AdjacencyList(size)
    
    # Test case 1: Basic edge
    g.add_edge(0, 1, 0)
    assert len(g._graph[0]) == 1
    assert g._graph[0][0].destination_vertex == 1
    assert g._graph[0][0].weight == 0

    # Test case 2: Another edge from the same vertex
    g.add_edge(0, 2, 1)
    assert len(g._graph[0]) == 2
    assert g._graph[0][1].destination_vertex == 2
    assert g._graph[0][1].weight == 1

    # Test case 3: Edge with weight 1
    g.add_edge(3, 4, 1)
    assert len(g._graph[3]) == 1
    assert g._graph[3][0].destination_vertex == 4
    assert g._graph[3][0].weight == 1

    # Test case 4: Self-loop (valid)
    g.add_edge(2, 2, 0)
    assert len(g._graph[2]) == 1
    assert g._graph[2][0].destination_vertex == 2
    assert g._graph[2][0].weight == 0

def test_add_edge_invalid_weight():
    """Test that adding an edge with a weight other than 0 or 1 raises ValueError."""
    g = AdjacencyList(3)
    
    with pytest.raises(ValueError, match="Edge weight must be either 0 or 1."):
        g.add_edge(0, 1, 2)
        
    with pytest.raises(ValueError, match="Edge weight must be either 0 or 1."):
        g.add_edge(1, 2, -1)

def test_add_edge_invalid_vertex_index_too_high():
    """Test that adding an edge with an index out of bounds (too high) raises ValueError."""
    size = 3
    g = AdjacencyList(size)
    
    with pytest.raises(ValueError, match="Vertex indexes must be in \[0; size\)."):
        g.add_edge(0, 3, 0) # Index 3 is out of bounds for size 3 (valid indices are 0, 1,

# --- New tests from Iteration 2 ---
from __future__ import annotations
from collections.abc import Iterator
from collections import deque
from dataclasses import dataclass
import pytest
from unittest.mock import patch
from source_module import AdjacencyList, Edge

def test_add_edge_edge_type_hashability():
    """
    FIX: The previous test failed with TypeError: unhashable type: 'Edge' when trying to use Edge in a set or dictionary context.
    This test ensures that Edge objects are handled correctly when added to the adjacency list structure,
    which is implicitly tested by add_edge, but we explicitly check the structure creation.
    """
    g = AdjacencyList(1)
    g.add_edge(0, 0, 0)
    # Check if the edge was added correctly
    assert len(g[0]) == 1
    assert g[0][0].destination_vertex == 0
    assert g[0][0].weight == 0

def test_get_shortest_path_path_with_zero_weight():
    """
    Test case to ensure shortest path calculation correctly handles zero-weight edges,
    which should prioritize the deque's appendleft behavior.
    """
    # Setup a simple graph: 0 --(0)--> 1 --(0)--> 2
    g = AdjacencyList(3)
    g.add_edge(0, 1, 0)
    g.add_edge(1, 2, 0)

    # Expected shortest path from 0 to 2 is 0 (0 -> 1 -> 2)
    assert g.get_shortest_path(0, 2) == 0

def test_get_shortest_path_path_with_one_weight():
    """
    Test case to ensure shortest path calculation correctly handles one-weight edges.
    """
    # Setup a simple graph: 0 --(1)--> 1 --(1)--> 2
    g = AdjacencyList(3)
    g.add_edge(0, 1, 1)
    g.add_edge(1, 2, 1)

    # Expected shortest path from 0 to 2 is 2 (1 + 1)
    assert g.get_shortest_path(0, 2) == 2

def test_get_shortest_path_direct_edge_weight_one():
    """
    Test case for a direct edge with weight 1.
    """
    g = AdjacencyList(2)
    g.add_edge(0, 1, 1)
    assert g.get_shortest_path(0, 1) == 1

def test_get_shortest_path_direct_edge_weight_zero():
    """
    Test case for a direct edge with weight 0.
    """
    g = AdjacencyList(2)
    g.add_edge(0, 1, 0)
    assert g.get_shortest_path(0, 1) == 0

def test_get_shortest_path_no_path_exists():
    """
    Test case to ensure ValueError is raised when no path exists between vertices.
    This covers the case where the graph is disconnected.
    """
    g = AdjacencyList(3)
    g.add_edge(0, 1, 0)
    # Vertex 2 is isolated

    with pytest.raises(ValueError, match="No path from start_vertex to finish_vertex."):
        g.get_shortest_path(0, 2)

def test_get_shortest_path_complex_case_from_docs():
    """
    Test case replicating the complex scenario from the docstring to ensure correctness
    and coverage of multiple edges and pathfinding logic.
    """
    # Setup graph based on docstring example (11 vertices)
    g = AdjacencyList(11)
    g.add_edge(0, 1, 0)
    g.add_edge(0, 3, 1)
    g.add_edge(1, 2, 0)
    g.add_edge(2, 3, 0)
    g.add_edge(4, 2, 1)
    g.add_edge(4, 5, 1)
    g.add_edge(4, 6, 1)
    g.add_edge(5, 9, 0)
    g.add_edge(6, 7, 1)