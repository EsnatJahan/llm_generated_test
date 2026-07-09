import pytest
from source_module import check_bipartite

def test_bipartite_simple_bipartite_graph():
    """Test a simple graph that is clearly bipartite (a path graph P3)."""
    # Graph with 3 vertices (0-1, 1-2). Adjacency matrix representation.
    # 0 connected to 1, 1 connected to 0 and 2, 2 connected to 1.
    # Adjacency list/matrix structure: adj_list[i][j] is True if edge exists.
    adj_list = [
        [False, True, False],  # Vertex 0 connected to 1
        [True, False, True],   # Vertex 1 connected to 0, 2
        [False, True, False]   # Vertex 2 connected to 1
    ]
    assert check_bipartite(adj_list) is True

def test_bipartite_complete_bipartite_graph():
    """Test a complete bipartite graph K2,2."""
    # Graph with 4 vertices, partitioned into {0, 1} and {2, 3}.
    # Edges: (0, 2), (0, 3), (1, 2), (1, 3)
    adj_list = [
        [False, False, True, True],  # 0 connected to 2, 3
        [False, False, True, True],  # 1 connected to 2, 3
        [True, True, False, False],  # 2 connected to 0, 1
        [True, True, False, False]   # 3 connected to 0, 1
    ]
    assert check_bipartite(adj_list) is True

def test_bipartite_disconnected_graph():
    """Test a graph consisting of two disconnected bipartite components."""
    # Component 1: 0-1
    # Component 2: 2-3
    adj_list = [
        [False, True, False, False],  # 0 connected to 1
        [True, False, False, False], # 1 connected to 0
        [False, False, False, True],  # 2 connected to 3
        [False, False, True, False]  # 3 connected to 2
    ]
    assert check_bipartite(adj_list) is True

def test_non_bipartite_odd_cycle_triangle():
    """Test a graph containing an odd cycle (a triangle C3), which is not bipartite."""
    # Triangle: 0-1, 1-2, 2-0
    adj_list = [
        [False, True, True],  # 0 connected to 1, 2
        [True, False, True],  # 1 connected to 0, 2
        [True, True, False]   # 2 connected to 0, 1
    ]
    assert check_bipartite(adj_list) is False

def test_non_bipartite_odd_cycle_C5():
    """Test a graph containing an odd cycle of length 5 (C5)."""
    # C5: 0-1-2-3-4-0
    adj_list = [
        [False, True, False, False, True],  # 0 connected to 1, 4
        [True, False, True, False, False],  # 1 connected to 0, 2
        [False, True, False, True, False],  # 2 connected to 1, 3
        [False, False, True, False, True],  # 3 connected to 2, 4
        [True, False, False, True, False]   # 4 connected to 3, 0
    ]
    assert check_bipartite(adj_list) is False

def test_non_bipartite_self_loop():
    """Test a graph containing a self-loop at vertex 0, which should immediately fail."""
    # Vertex 0 has a self-loop (adj_list[0][0] is True)
    adj_list = [
        [True, False],  # Vertex 0 has a self-loop
        [False, False]
    ]
    assert check_bipartite(adj_list) is False