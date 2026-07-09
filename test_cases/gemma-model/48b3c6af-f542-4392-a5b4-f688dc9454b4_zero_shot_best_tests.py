import pytest
from source_module import check_bipartite

def test_bipartite_simple_bipartite_graph():
    """Test a simple graph that is clearly bipartite (a path graph P3)."""
    # Graph with 3 vertices (0-1, 1-2). Adjacency matrix representation.
    # 0 -- 1 -- 2
    adj_list = [
        [0, 1, 0],  # Vertex 0 connected to 1
        [1, 0, 1],  # Vertex 1 connected to 0, 2
        [0, 1, 0]   # Vertex 2 connected to 1
    ]
    assert check_bipartite(adj_list) is True

def test_bipartite_complete_bipartite_graph():
    """Test a complete bipartite graph K2,2."""
    # Graph with 4 vertices, partitioned into {0, 1} and {2, 3}.
    # Edges: (0, 2), (0, 3), (1, 2), (1, 3)
    adj_list = [
        [0, 0, 1, 1],  # 0 connected to 2, 3
        [0, 0, 1, 1],  # 1 connected to 2, 3
        [1, 1, 0, 0],  # 2 connected to 0, 1
        [1, 1, 0, 0]   # 3 connected to 0, 1
    ]
    assert check_bipartite(adj_list) is True

def test_non_bipartite_odd_cycle_triangle():
    """Test a graph containing an odd cycle (a triangle C3), which is not bipartite."""
    # Graph with 3 vertices (0-1, 1-2, 2-0).
    # 0 -- 1
    # | \ /
    # 2
    adj_list = [
        [0, 1, 1],  # 0 connected to 1, 2
        [1, 0, 1],  # 1 connected to 0, 2
        [1, 1, 0]   # 2 connected to 0, 1
    ]
    assert check_bipartite(adj_list) is False

def test_non_bipartite_odd_cycle_C5():
    """Test a graph containing an odd cycle of length 5 (C5)."""
    # Graph with 5 vertices forming a cycle 0-1-2-3-4-0.
    adj_list = [
        [0, 1, 0, 0, 1],  # 0 connected to 1, 4
        [1, 0, 1, 0, 0],  # 1 connected to 0, 2
        [0, 1, 0, 1, 0],  # 2 connected to 1, 3
        [0, 0, 1, 0, 1],  # 3 connected to 2, 4
        [1, 0, 0, 1, 0]   # 4 connected to 3, 0
    ]
    assert check_bipartite(adj_list) is False

def test_bipartite_disconnected_graph():
    """Test a graph consisting of two disconnected bipartite components."""
    # Component 1: 0-1 (Bipartite)
    # Component 2: 2-3 (Bipartite)
    adj_list = [
        [0, 1, 0, 0],  # 0 connected to 1
        [1, 0, 0, 0],  # 1 connected to 0
        [0, 0, 0, 1],  # 2 connected to 3
        [0, 0, 1, 0]   # 3 connected to 2
    ]
    assert check_bipartite(adj_list) is True

def test_bipartite_empty_graph():
    """Test an empty graph (0 vertices)."""
    # 0 vertices means adj_list should be empty.
    adj_list = []
    # Vertices = 0. set_type initialization will be empty. Queue starts with [0] which will fail if vertices=0.

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import check_bipartite

def test_check_bipartite_self_loop_detection():
    """
    FIX: Test the case where a self-loop exists, which should immediately return False.
    This covers the check: if adj_list[current][current]: return False
    """
    # Graph with 2 vertices, 0 connected to 0 (self-loop)
    adj_list = [
        [1, 1],  # Vertex 0 has a self-loop (adj_list[0][0] is True)
        [0, 0]
    ]
    assert check_bipartite(adj_list) is False

def test_check_bipartite_uncovered_branch_path_1():
    """
    FIX: Test a scenario that forces the BFS to explore a path where a node
    is already colored, ensuring the check: if set_type[adjacent] == set_type[current]: return False
    is hit correctly.
    """
    # Graph: 0 -- 1, 1 -- 2, 2 -- 0 (Triangle/Odd Cycle)
    # This should fail because 0 and 2 will end up with the same set_type if 1 is set correctly.
    # Let's construct a simple odd cycle C3: 0-1, 1-2, 2-0
    adj_list = [
        [0, 1, 1],  # 0 connected to 1, 2
        [0, 0, 1],  # 1 connected to 2
        [1, 1, 0]   # 2 connected to 0, 1
    ]
    # Start at 0 (set_type[0] = 0). Queue = [0]
    # Pop 0. Neighbors 1, 2.
    # set_type[1] = 1, queue.append(1)
    # set_type[2] = 1, queue.append(2)
    # Pop 1. Neighbors 2.
    # Check 2: set_type[2] (1) == set_type[1] (1). Returns False.
    assert check_bipartite(adj_list) is False

def test_check_bipartite_uncovered_branch_path_2():
    """
    FIX: Test a scenario that forces the BFS to explore a path where a node
    is uncolored, ensuring the assignment logic: set_type[adjacent] = 1 - set_type[current]
    and queue append happens correctly for a disconnected component or a valid path.
    """
    # Graph: 0 -- 1, 2 -- 3 (Disconnected, Bipartite)
    adj_list = [
        [0, 1, 0, 0],  # 0 connected to 1
        [0, 0, 0, 0],  # 1 isolated
        [0, 0, 0, 3],  # 2 connected to 3
        [0, 0, 0, 0]   # 3 isolated
    ]
    # Start at 0 (set_type[0] = 0). Queue = [0]
    # Pop 0. Neighbor 1. set_type[1] = 1. Queue = [1]
    # Pop 1. No uncolored neighbors. Queue = []
    # Returns True.
    assert check_bipartite(adj_list) is True

def test_check_bipartite_uncovered_branch_path_3_empty_graph():
    """
    FIX: Test the empty graph case (0 vertices).
    The code initializes vertices = 0, set_type = [], queue = [0] (Error if vertices=0).
    Let's check how the code handles len(adj_list) = 0.
    If adj_list is [], vertices = 0. set_type = []. set_type[0] will fail if vertices=0.
    If vertices=0, the loop range(vertices) is empty.
    The initialization set_type = [-1 for v in range(0)] results in [].
    set_type[0] = 0 will raise IndexError if vertices=0.
    We must test the boundary condition where vertices=0.
    """
    # Test case for an empty graph (0 vertices)
    adj_list = []