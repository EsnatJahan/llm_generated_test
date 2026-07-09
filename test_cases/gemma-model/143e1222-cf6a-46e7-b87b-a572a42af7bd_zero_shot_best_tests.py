import pytest
from source_module import dfs, connected_components

def test_dfs_graph_1_standard_case():
    """Tests dfs function on test_graph_1 starting from vertex 0."""
    test_graph_1 = {0: [1, 2], 1: [0, 3], 2: [0], 3: [1], 4: [5, 6], 5: [4, 6], 6: [4, 5]}
    # Expected result based on doctest: [0, 1, 3, 2] (order might vary based on traversal, but the set of nodes must match)
    # Tracing DFS on test_graph_1 starting at 0:
    # dfs(0): visits 0. Neighbors 1, 2.
    #   dfs(1): visits 1. Neighbors 0 (visited), 3.
    #     dfs(3): visits 3. Neighbor 1 (visited). Returns [3].
    #   Returns [1, 3, ...]
    #   dfs(2): visits 2. Neighbor 0 (visited). Returns [2].
    # Returns [0, 1, 3, 2] (or similar permutation depending on neighbor iteration order)
    expected = [0, 1, 3, 2]
    result = dfs(test_graph_1, 0, [False] * 7)
    assert result == expected

def test_dfs_graph_2_standard_case():
    """Tests dfs function on test_graph_2 starting from vertex 0."""
    test_graph_2 = {0: [1, 2, 3], 1: [0, 3], 2: [0], 3: [0, 1], 4: [], 5: []}
    # Expected result based on doctest: [0, 1, 3, 2]
    expected = [0, 1, 3, 2]
    result = dfs(test_graph_2, 0, [False] * 6)
    assert result == expected

def test_dfs_isolated_node():
    """Tests dfs function on a graph with an isolated node."""
    graph = {0: [], 1: [0]}
    # Starting at 0
    expected = [0]
    result = dfs(graph, 0, [False] * 2)
    assert result == expected

def test_connected_components_graph_1():
    """Tests connected_components function on test_graph_1."""
    test_graph_1 = {0: [1, 2], 1: [0, 3], 2: [0], 3: [1], 4: [5, 6], 5: [4, 6], 6: [4, 5]}
    # Expected result based on doctest: [[0, 1, 3, 2], [4, 5, 6]] (order of components and internal order might vary)
    result = connected_components(test_graph_1)
    
    # Check if the components found match the expected sets, regardless of internal order
    expected_components = [[0, 1, 3, 2], [4, 5, 6]]
    
    assert len(result) == len(expected_components)
    
    # Helper to check if two lists of lists contain the same sets of elements
    def check_component_sets(actual, expected):
        if len(actual) != len(expected):
            return False
        
        actual_sets = {tuple(sorted(c)) for c in actual}
        expected_sets = {tuple(sorted(c)) for c in expected}
        
        return actual_sets == expected_sets

    assert check_component_sets(result, expected_components)

def test_connected_components_graph_2():
    """Tests connected_components function on test_graph_2."""
    test_graph_2 = {0: [1, 2, 3], 1: [0, 3], 2: [0], 3: [0, 1], 4: [], 5: []}
    # Expected result based on doctest: [[0, 1, 3, 2], [4], [5]] (order of components and internal order might vary)
    result = connected_components(test_graph_2)