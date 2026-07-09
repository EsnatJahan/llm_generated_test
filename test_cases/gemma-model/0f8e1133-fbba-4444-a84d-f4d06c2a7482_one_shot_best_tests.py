from collections import defaultdict
import pytest
from source_module import Graph

def test_graph_initialization():
    """Test initialization of the Graph class."""
    graph = Graph(5)
    assert graph.vertex_count == 5

# --- New tests from Iteration 2 ---
from collections import defaultdict
import pytest
from unittest.mock import patch
from source_module import Graph

def test_dfs_util_basic_reachability():
    """
    Test the dfs_util method to ensure it correctly marks visited nodes
    and recursively explores neighbors.
    """
    # Setup: Create a graph with 3 vertices (0, 1, 2) and edges 0->1, 0->2
    g = Graph(3)
    g.add_edge(0, 1)
    g.add_edge(0, 2)

    # We will manually trace the execution path for dfs_util(0, visited)
    visited = [False] * 3
    g.dfs_util(0, visited)

    # Expected: Node 0, 1, and 2 should be visited
    assert visited == [True, True, True]

def test_dfs_util_no_edges():
    """
    Test dfs_util when a node has no outgoing edges.
    """
    # Setup: Create a graph with 3 vertices (0, 1, 2) and no edges
    g = Graph(3)
    # No edges added

    visited = [False] * 3
    # Calling dfs_util on node 1 (which has no outgoing edges)
    g.dfs_util(1, visited)

    # Expected: Only node 1 should be visited
    assert visited == [False, True, False]

def test_dfs_no_reachability():
    """
    Test dfs when not all nodes are reachable from node 0.
    This covers the case where dfs returns False.
    """
    # Setup: Create a graph with 3 vertices (0, 1, 2) and edge 0->1
    g = Graph(3)
    g.add_edge(0, 1)
    # Node 2 is unreachable from 0

    # Expected: dfs() should return False
    assert g.dfs() is False

def test_dfs_full_reachability():
    """
    Test dfs when all nodes are reachable from node 0.
    This covers the case where dfs returns True.
    """
    # Setup: Create a fully connected graph (cycle 0->1->2->0)
    g = Graph(3)
    g.add_edge(0, 1)
    g.add_edge(1, 2)
    g.add_edge(2, 0)

    # Expected: dfs() should return True
    assert g.dfs() is True

def test_reverse_graph_creation():
    """
    Test the reverse_graph method to ensure it correctly inverts all edges.
    """
    # Setup: Graph with 3 vertices and edges 0->1, 0->2
    g = Graph(3)
    g.add_edge(0, 1)
    g.add_edge(0, 2)

    rev_g = g.reverse_graph()

    # Expected: reverse_graph should have edges 1->0 and 2->0
    # Check if the reverse graph structure is correct.
    # We check if 1 has an edge to 0, and 2 has an edge to 0.
    assert 0 in rev_g.graph and 1 in rev_g.graph[0]
    assert 0 in rev_g.graph and 2 in rev_g.graph[0]
    # Check that the original graph structure is preserved (no original edges remain)
    assert 1 not in rev_g.graph[0] # Should not have 1->0 in reverse graph

def test_is_strongly_connected_true_simple_cycle():
    """
    Test is_strongly_connected for a simple strongly connected graph (a cycle).
    This covers the path: dfs() -> reverse_graph() -> reversed_graph.dfs()
    """
    # Setup: Cycle 0 -> 1 -> 0 (2 vertices)
    g = Graph(2)
    g.add_edge(0, 1)
    g.add_edge(1, 0)

    # Expected: Should be strongly connected
    assert g.is_strongly_connected() is True

def test_is_strongly_connected_false_one_way():
    """
    Test is_strongly_connected for a graph that is not strongly connected (one-way).
    This covers the path where dfs() succeeds but reversed_graph().dfs() fails.
    """