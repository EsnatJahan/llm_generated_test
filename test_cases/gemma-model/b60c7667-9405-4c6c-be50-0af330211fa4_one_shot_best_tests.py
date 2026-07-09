import pytest
from source_module import topological_sort

def test_topological_sort_example_dag():
    """
    Tests the topological_sort function with a standard Directed Acyclic Graph (DAG)
    as provided in the documentation example.
    """
    graph = {0: [1, 2], 1: [3], 2: [3], 3: [4, 5], 4: [], 5: []}
    expected_order = [0, 1, 2, 3, 4, 5]
    result = topological_sort(graph)
    assert result == expected_order

def test_topological_sort_graph_with_cycle():
    """
    Tests the topological_sort function when the graph contains a cycle,
    expecting None as the result.
    """
    graph_with_cycle = {0: [1], 1: [2], 2: [0]}
    result = topological_sort(graph_with_cycle)
    assert result is None

def test_topological_sort_simple_linear_graph():
    """
    Tests a simple linear graph (0 -> 1 -> 2) to ensure correct ordering.
    """
    graph = {0: [1], 1: [2], 2: []}
    expected_order = [0, 1, 2]
    result = topological_sort(graph)
    assert result == expected_order

def test_topological_sort_disconnected_dag():
    """
    Tests a disconnected DAG where multiple starting points exist.
    """
    graph = {0: [1], 2: [3], 4: []}
    # Vertices 0, 2, 4 have indegree 0. Order depends on iteration order for 0, 2, 4.
    # Kahn's algorithm processes based on queue order.
    result = topological_sort(graph)
    assert result is not None
    assert len(result) == 4
    
    # Check constraints: 0 must precede 1, 2 must precede 3
    try:
        index_0 = result.index(0)
        index_1 = result.index(1)
        assert index_0 < index_1
        
        index_2 = result.index(2)
        index_3 = result.index(3)
        assert index_2 < index_3
    except ValueError:
        pytest.fail("Graph structure implies missing nodes in result.")


def test_topological_sort_single_node():
    """
    Tests the edge case of a graph containing only a single node with no edges.
    """
    graph = {0: []}
    expected_order = [0]
    result = topological_sort(graph)
    assert result == expected_order

def test_topological_sort_empty_graph():
    """
    Tests the edge case of an empty graph.
    """
    graph = {}
    result = topological_sort(graph)
    assert result == []

def test_topological_sort_self_loop_cycle():
    """
    Tests a graph containing a self-loop, which constitutes a cycle.
    """
    graph = {0: [0]}
    result = topological_sort(graph)
    assert result is None

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import topological_sort

def test_topological_sort_disconnected_dag():
    """
    FIX: This test failed previously. It tests a disconnected DAG to ensure
    the algorithm correctly handles multiple components by starting BFS from
    all zero in-degree nodes.
    """
    # Create a disconnected DAG: {0: [1], 2: [3]}
    # Vertices are 0, 1, 2, 3. Total 4 vertices.
    graph = {0: [1], 2: [3]}
    # Expected order: 0 must come before 1. 2 must come before 3.
    # Possible valid orders: [0, 2, 1, 3] or [2, 0, 3, 1] etc.
    # Since 0 and 2 have in-degree 0, the order depends on queue processing.
    # If 0 is processed first: [0, 2, 1, 3]
    # If 2 is processed first: [2, 0, 3, 1]
    
    result = topological_sort(graph)
    
    # Check if the result is a valid topological sort
    if result is not None:
        # Check edge 0 -> 1
        try:
            index_0 = result.index(0)
            index_1 = result.index(1)
            assert index_0 < index_1
        except ValueError:
            pytest.fail("Vertex 0 or 1 not found in result.")
            
        # Check edge 2 -> 3
        try:
            index_2 = result.index(2)
            index_3 = result.index(3)
            assert index_2 < index_3
        except ValueError:
            pytest.fail("Vertex 2 or 3 not found in result.")
            
        # Check length
        assert len(result) == 4
    else:
        pytest.fail("Expected a topological sort, but got None.")


def test_topological_sort_empty_graph():
    """
    This test checks the edge case of an empty graph (no vertices).
    The implementation relies on len(graph) to size indegree, which might fail
    if graph is truly empty, but if graph is {}, len(graph) is 0.
    """
    graph = {}
    result = topological_sort(graph)
    # If graph is {}, len(graph) is 0. indegree = []. Loop for indegree calculation does nothing.
    # Loop for adding to queue does nothing. processed_vertices_count = 0. len(graph) = 0.
    assert result == []


def test_topological_sort_single_node():
    """
    This test checks the edge case of a graph with a single node and no edges.
    """
    graph = {0: []}
    result = topological_sort(graph)
    assert result == [0]


def test_topological_sort_self_loop_cycle():
    """
    This test verifies the cycle detection mechanism for a self-loop (0 -> 0).
    This should result in None because the in-degree of 0 will never drop to 0
    unless it has an incoming edge from elsewhere, which it doesn't here.
    """
    graph = {0: [0]}
    result = topological_sort(graph)
    assert result is None


def test_topological_sort_complex_dag_with_multiple_starts():
    """
    FIX: Adding a complex DAG to test robustness, ensuring correct handling of
    multiple starting nodes and complex dependencies.
    Graph: {0: [2], 1: [2], 2: [3], 3: []}
    In-degrees: 0:0, 1:0, 2:2, 3:1.
    Expected starts: 0, 1.
    Possible valid orders: [0, 1, 2, 3] or [1, 0, 2, 3].
    """
    graph = {0: [2], 1: [2], 2: [3], 3: []}
    result = topological_sort(graph)
    
    if result is not None:
        assert len(result) == 4
        
        # Check dependencies: 0 before 2, 1 before 2, 2 before 3