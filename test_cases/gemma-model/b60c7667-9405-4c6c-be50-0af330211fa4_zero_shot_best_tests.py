import pytest
from source_module import topological_sort

def test_topological_sort_example_dag():
    """
    Tests the topological_sort function with the example DAG provided in the docstring.
    """
    graph = {0: [1, 2], 1: [3], 2: [3], 3: [4, 5], 4: [], 5: []}
    expected_order = [0, 1, 2, 3, 4, 5]
    result = topological_sort(graph)
    assert result == expected_order

def test_topological_sort_simple_linear_graph():
    """
    Tests a simple linear graph (0 -> 1 -> 2).
    """
    graph = {0: [1], 1: [2], 2: []}
    expected_order = [0, 1, 2]
    result = topological_sort(graph)
    assert result == expected_order

def test_topological_sort_graph_with_multiple_starts():
    """
    Tests a graph where multiple nodes have an in-degree of zero initially.
    """
    graph = {0: [2], 1: [2], 2: []}
    # Possible valid orders: [0, 1, 2] or [1, 0, 2]
    result = topological_sort(graph)
    assert result is not None
    assert len(result) == 3
    assert result.index(0) < result.index(2)
    assert result.index(1) < result.index(2)

def test_topological_sort_empty_graph():
    """
    Tests the case of an empty graph.
    """
    graph = {}
    # len(graph) is 0. indegree will be []. processed_vertices_count will be 0.
    result = topological_sort(graph)
    assert result == []

def test_topological_sort_single_node():
    """
    Tests a graph with a single isolated node.
    """
    graph = {0: []}
    expected_order = [0]
    result = topological_sort(graph)
    assert result == expected_order

def test_topological_sort_graph_with_isolated_nodes():
    """
    Tests a graph containing isolated nodes alongside a connected component.
    """
    graph = {0: [1], 1: [], 2: []}
    # Nodes are 0, 1, 2. 0 must come before 1. 2 can be anywhere relative to 0/1.
    result = topological_sort(graph)
    assert result is not None
    assert len(result) == 3
    assert result.index(0) < result.index(1)

def test_topological_sort_graph_with_cycle():
    """
    Tests the case where the graph contains a cycle, expecting None.
    Based on the docstring example: {0: [1], 1: [2], 2: [0]}
    """
    graph_with_cycle = {0: [1], 1: [2], 2: [0]}
    result = topological_sort(graph_with_cycle)
    assert result is None

def test_topological_sort_complex_dag():
    """
    Tests a more complex DAG structure.
    Graph: 0 -> 1, 0 -> 2, 1 -> 3, 2 -> 3, 3 -> 4
    """
    graph = {0: [1, 2], 1: [3], 2: [3], 3: [4], 4: []}
    result = topological_sort(graph)
    assert result is not None
    assert len(result) == 5

    # Check ordering constraints: 0 before 1, 0 before 2, 1/2 before 3, 3 before 4
    idx_0 = result.index(0)
    idx_1 = result.index(1)
    idx_2 = result.index(2)
    idx_3 = result.index(3)
    idx_4 = result.index(4)

    assert idx_0 < idx_1
    assert idx_0 < idx_2
    assert idx_1 < idx_3
    assert idx_2 < idx_3
    assert idx_3 < idx_4