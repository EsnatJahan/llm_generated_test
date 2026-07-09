from __future__ import annotations
from collections.abc import Iterator
from collections import deque
from dataclasses import dataclass
import pytest
from source_module import AdjacencyList, Edge

def test_adjacency_list_initialization():
    """Test that AdjacencyList initializes correctly with a given size."""
    size = 5
    g = AdjacencyList(size)
    assert g.size == size
    # Check if the internal graph structure is initialized (list of empty lists)
    assert len(g._graph) == size
    assert all(not adj_list for adj_list in g._graph)

def test_adjacency_list_getitem(mocker):
    """Test the __getitem__ method to retrieve adjacent edges."""
    size = 3
    g = AdjacencyList(size)
    
    # Add an edge from 0 to 1
    g.add_edge(0, 1, 0)
    
    # Add an edge from 0 to 2
    g.add_edge(0, 2, 1)
    
    # Add an edge from 1 to 0
    g.add_edge(1, 0, 0)

    # Test retrieval for vertex 0
    edges_0 = list(g[0])
    assert len(edges_0) == 2
    assert any(edge.destination_vertex == 1 and edge.weight == 0 for edge in edges_0)
    assert any(edge.destination_vertex == 2 and edge.weight == 1 for edge in edges_0)

    # Test retrieval for vertex 1
    edges_1 = list(g[1])
    assert len(edges_1) == 1
    assert edges_1[0].destination_vertex == 0
    assert edges_1[0].weight == 0

    # Test retrieval for vertex 2 (isolated)
    edges_2 = list(g[2])
    assert len(edges_2) == 0

def test_add_edge_valid_cases():
    """Test adding edges with valid weights (0 or 1) and valid vertex indices."""
    size = 4
    g = AdjacencyList(size)

    # Test case 1: Add edge with weight 0
    g.add_edge(0, 1, 0)
    assert len(g._graph[0]) == 1
    assert g._graph[0][0].destination_vertex == 1
    assert g._graph[0][0].weight == 0

    # Test case 2: Add edge with weight 1
    g.add_edge(0, 2, 1)
    assert len(g._graph[0]) == 2
    assert g._graph[0][1].destination_vertex == 2
    assert g._graph[0][1].weight == 1

    # Test case 3: Add edge from a different source
    g.add_edge(1, 3, 1)
    assert len(g._graph[1]) == 1
    assert g._graph[1][0].destination_vertex == 3
    assert g._graph[1][0].weight == 1

def test_add_edge_invalid_weight():
    """Test that ValueError is raised when edge weight is not 0 or 1."""
    g = AdjacencyList(3)
    
    with pytest.raises(ValueError, match="Edge weight must be either 0 or 1."):
        g.add_edge(0, 1, 2)
    
    with pytest.raises(ValueError, match="Edge weight must be either 0 or 1."):
        g.add_edge(1, 2, -1)

def test_add_edge_invalid_vertex_index_too_high():
    """Test that ValueError is raised when destination vertex index is out of bounds (too high)."""
    size = 3
    g = AdjacencyList(size)
    
    with pytest.raises(ValueError, match="Vertex indexes must be in \[0; size\)."):
        g.add_edge(0, 3, 1) # Index 3 is out of bounds for size 3 (valid indices 0, 1, 2)

def test_add_edge_invalid_vertex_index_negative():
    """Test that ValueError is raised when destination vertex index is negative."""
    size = 3
    g = AdjacencyList(size)

# --- New tests from Iteration 2 ---
from __future__ import annotations
from collections.abc import Iterator
from collections import deque
from dataclasses import dataclass
import pytest
from unittest.mock import patch
from source_module import AdjacencyList, Edge

def test_add_edge_valid_weights_and_indices():
    """Test adding edges with valid weights (0 or 1) and valid vertex indices."""
    # Test case derived from doctest: g = AdjacencyList(2), add(0, 1, 0), add(1, 0, 1)
    g = AdjacencyList(2)
    g.add_edge(0, 1, 0)
    g.add_edge(1, 0, 1)
    
    # Check list(g[0]) -> [Edge(destination_vertex=1, weight=0)]
    assert list(g[0]) == [Edge(destination_vertex=1, weight=0)]
    # Check list(g[1]) -> [Edge(destination_vertex=0, weight=1)]
    assert list(g[1]) == [Edge(destination_vertex=0, weight=1)]

def test_add_edge_invalid_weight_raises_value_error():
    """Test that adding an edge with a weight other than 0 or 1 raises ValueError."""
    g = AdjacencyList(5)
    with pytest.raises(ValueError, match="Edge weight must be either 0 or 1."):
        g.add_edge(0, 1, 2)

def test_add_edge_invalid_vertex_index_raises_value_error():
    """Test that adding an edge with an out-of-bounds vertex index raises ValueError."""
    g = AdjacencyList(3)  # Valid indices are 0, 1, 2
    with pytest.raises(ValueError, match="Vertex indexes must be in \[0; size\)."):
        g.add_edge(0, 3, 1)
    
    with pytest.raises(ValueError, match="Vertex indexes must be in \[0; size\)."):
        g.add_edge(-1, 1, 0)

def test_get_shortest_path_simple_path_weight_zero():
    """Test a simple path where the shortest distance is 0 (only 0-weight edges)."""
    # FIX: Test a path that should result in distance 0.
    g = AdjacencyList(3)
    g.add_edge(0, 1, 0)
    g.add_edge(1, 2, 0)
    
    # Expected: shortest path from 0 to 2 is 0
    assert g.get_shortest_path(0, 2) == 0

def test_get_shortest_path_simple_path_weight_one():
    """Test a simple path where the shortest distance is 1 (only 1-weight edges)."""
    # FIX: Test a path that should result in distance 1.
    g = AdjacencyList(3)
    g.add_edge(0, 1, 1)
    g.add_edge(1, 2, 0) # Total path 1 + 0 = 1
    
    # Expected: shortest path from 0 to 2 is 1
    assert g.get_shortest_path(0, 2) == 1

def test_get_shortest_path_multiple_paths_chooses_shortest():
    """Test a scenario where multiple paths exist, ensuring the shortest path is chosen."""
    # FIX: Test a scenario with competing paths (0-weight vs 1-weight).
    g = AdjacencyList(4)
    g.add_edge(0, 1, 1) # Path 1: 0 -> 1 (cost 1)
    g.add_edge(0, 2, 0) # Path 2: 0 -> 2 (cost 0)
    g.add_edge(2, 3, 0) # Path 2 total: 0 -> 2 -> 3 (cost 0)
    g.add_edge(1, 3, 1) # Path 1 total: 0 -> 1 -> 3 (cost 1 + 1 = 2)
    
    # Shortest path from 0 to 3 should be 0 (via 0->2->3)
    assert g.get_shortest_path(0, 3) == 0