import pytest
from collections import defaultdict
from source_module import Graph

def test_graph_initialization():
    """Test that the Graph is initialized correctly with the specified vertex count."""
    graph = Graph(5)
    assert graph.vertex_count == 5
    assert graph.graph == defaultdict(list)

def test_add_edge(Graph):
    """Test adding a single edge to the graph."""
    graph = Graph(3)
    graph.add_edge(0, 1)
    graph.add_edge(0, 2)
    
    # Check the internal structure of the graph dictionary
    assert graph.graph[0] == [1, 2]
    assert graph.graph[1] == []
    assert graph.graph[2] == []

def test_add_edge_multiple_edges(Graph):
    """Test adding multiple edges from the same source."""
    graph = Graph(4)
    graph.add_edge(0, 1)
    graph.add_edge(0, 2)
    graph.add_edge(0, 3)
    
    assert graph.graph[0] == [1, 2, 3]

def test_dfs_all_reachable_from_zero_success(Graph):
    """Test DFS when all nodes are reachable from node 0."""
    # Graph: 0 -> 1, 1 -> 2
    graph = Graph(3)
    graph.add_edge(0, 1)
    graph.add_edge(1, 2)
    
    assert graph.dfs() is True

def test_dfs_all_reachable_from_zero_failure(Graph):
    """Test DFS when not all nodes are reachable from node 0."""
    # Graph: 0 -> 1, 2 is isolated
    graph = Graph(3)
    graph.add_edge(0, 1)
    
    # Node 2 is unreachable from 0
    assert graph.dfs() is False

def test_dfs_single_node_graph_success(Graph):
    """Test DFS on a graph with only one node (node 0)."""
    graph = Graph(1)
    # No edges added
    assert graph.dfs() is True

def test_dfs_single_node_graph_with_self_loop_success(Graph):
    """Test DFS on a graph with one node and a self-loop."""
    graph = Graph(1)
    graph.add_edge(0, 0)
    assert graph.dfs() is True

def test_dfs_disconnected_graph_failure(Graph):
    """Test DFS on a graph where nodes are disconnected."""
    # Graph: 0 -> 1, 2 -> 3 (assuming vertex_count=4)
    graph = Graph(4)
    graph.add_edge(0, 1)
    graph.add_edge(2, 3)
    
    # Node 2 is not reachable from 0
    assert graph.dfs() is False

def test_dfs_complex_reachable_graph_success(Graph):
    """Test DFS on a more complex graph where all nodes are reachable from 0."""
    # Graph: 0 -> 1, 0 -> 2, 1 -> 3, 2 -> 3
    graph = Graph(4)
    graph.add_edge(0, 1)
    graph.add_edge(0, 2)
    graph.add_edge(1, 3)
    graph.add_edge(2, 3)
    
    assert graph.dfs() is True

def test_reverse_graph_simple_case(Graph):
    """Test reverse_graph on a simple directed edge."""
    # Original: 0 -> 1
    graph = Graph(2)
    graph.add_edge(0, 1)
    
    rev_graph = graph.reverse_graph()
    
    # Check structure of reverse graph: 1 -> 0
    assert rev_graph.vertex_count == 2
    assert rev_graph.graph[1] == [0]
    assert rev_graph.graph[0] == []

def test_reverse_graph_multiple_edges(Graph):
    """Test reverse_graph with multiple edges."""
    # Original: 0 -> 1, 0 -> 2
    graph = Graph(3)
    graph.add_edge(0, 1)
    graph.add_

# --- New tests from Iteration 2 ---
from unittest.mock import call
from collections import defaultdict
import pytest
from unittest.mock import patch
from source_module import Graph

@pytest.fixture
def graph_with_cycle():
    """Fixture for a graph that is strongly connected (a simple cycle 0->1->2->0)."""
    g = Graph(3)
    g.add_edge(0, 1)
    g.add_edge(1, 2)
    g.add_edge(2, 0)
    return g

@pytest.fixture
def graph_not_connected():
    """Fixture for a graph that is not strongly connected (0->1, 2 isolated)."""
    g = Graph(3)
    g.add_edge(0, 1)
    return g

def test_dfs_util_reachability(graph_with_cycle):
    """
    FIX: Test the internal DFS utility function to ensure it correctly marks visited nodes
    when starting from a specific source node in a connected graph.
    This covers the logic inside dfs_util.
    """
    g = graph_with_cycle
    # We need to check the internal state, which is hard without direct access,
    # but we can test the outcome of dfs() which relies on dfs_util.
    # Since dfs() checks if ALL nodes are reachable from 0, this tests dfs_util's propagation.
    assert g.dfs() is True

def test_dfs_not_connected(graph_not_connected):
    """
    FIX: Test the case where not all nodes are reachable from node 0.
    This tests the failure path in dfs() where visited != [True]*vertex_count.
    """
    g = graph_not_connected
    # Graph: 0 -> 1. Node 2 is unreachable from 0.
    assert g.dfs() is False

def test_is_strongly_connected_true(graph_with_cycle):
    """
    Test case for a graph known to be strongly connected (a cycle).
    This tests the full logic path: dfs() succeeds AND reverse_graph().dfs() succeeds.
    """
    g = graph_with_cycle
    # Expected: dfs() is True, reverse_graph() creates a graph where 0->2->1->0 exists,
    # so reversed_graph.dfs() should also be True.
    assert g.is_strongly_connected() is True

def test_is_strongly_connected_false_no_path_back(graph_not_connected):
    """
    Test case for a graph that is not strongly connected.
    This tests the path where dfs() succeeds, but reversed_graph().dfs() fails.
    """
    g = graph_not_connected
    # Graph: 0 -> 1. Reverse graph: 1 -> 0.
    # dfs() succeeds (0 reaches 0, 1).
    # reversed_graph.dfs() starts at 0. 0 reaches 1. 1 cannot reach 0. So reversed_graph.dfs() fails.
    assert g.is_strongly_connected() is False

def test_is_strongly_connected_false_no_path_forward(graph_not_connected):
    """
    Test case where the forward path exists but the reverse path does not (a directed line).
    This ensures the logic correctly handles the failure of the second DFS call.
    """
    g = Graph(2)
    g.add_edge(0, 1)
    # Forward: 0 reaches 1.
    # Reverse: 1 has no outgoing edges. If we start DFS from 0 in reverse graph,
    # it might fail if 0 is not reachable from 1 (which is true here).
    # Let's check the structure:
    # Original: {0: [1]}
    # Reverse: {1: [0]}
    # dfs() on original: True (0->1)
    # reverse_graph: {1: [0]}
    # reversed_graph.dfs() starts at 0. 0 has no outgoing edges in reverse graph. Fails.
    assert g.is_strongly_connected() is False

def test_reverse_graph_structure(graph_with_cycle):
    """
    FIX: Test the reverse_graph method explicitly to ensure edges are correctly flipped
    and the resulting graph structure is correct.
    This covers lines related to iterating through self.graph and adding edges to reverse_graph.
    """
    g = graph_with_cycle
    reverse_g = g.reverse_graph()